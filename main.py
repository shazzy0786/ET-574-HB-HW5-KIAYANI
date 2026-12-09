
import wx
from data_visualizer import WineData


class WineVisualizerApp(wx.Frame):
    """Desktop application for exploring Wine Quality data."""

    def __init__(self):
        super().__init__(
            parent=None,
            title="Wine Quality Data Visualizer",
            size=(650, 450)
        )

        self.wine = WineData()

        panel = wx.Panel(self)
        main_sizer = wx.BoxSizer(wx.VERTICAL)

        title = wx.StaticText(
            panel,
            label="UCI Wine Quality Data Analyzer"
        )

        title_font = title.GetFont()
        title_font.PointSize += 7
        title_font = title_font.Bold()
        title.SetFont(title_font)

        main_sizer.Add(title, 0, wx.ALL | wx.CENTER, 20)

        description = wx.StaticText(
            panel,
            label="Explore red wine data using Python, Pandas and NumPy."
        )
        main_sizer.Add(description, 0, wx.ALL | wx.CENTER, 10)

        load_button = wx.Button(
            panel,
            label="Load Wine Dataset"
        )

        graph_button = wx.Button(
            panel,
            label="Show Quality Graph"
        )

        main_sizer.Add(load_button, 0, wx.ALL | wx.CENTER, 10)
        main_sizer.Add(graph_button, 0, wx.ALL | wx.CENTER, 10)

        self.output = wx.TextCtrl(
            panel,
            style=wx.TE_MULTILINE | wx.TE_READONLY,
            size=(-1, 180)
        )

        main_sizer.Add(
            self.output,
            1,
            wx.EXPAND | wx.ALL,
            15
        )

        panel.SetSizer(main_sizer)

        load_button.Bind(wx.EVT_BUTTON, self.load_dataset)
        graph_button.Bind(wx.EVT_BUTTON, self.show_graph)

        self.Centre()

    def load_dataset(self, event):
        try:
            self.wine.load_data()
            summary = self.wine.get_summary()

            message = (
                "DATASET LOADED SUCCESSFULLY!\n\n"
                f"Total records: {summary['records']}\n"
                f"Number of columns: {summary['columns']}\n"
                f"Average wine quality: "
                f"{summary['average_quality']}\n"
                f"Average alcohol: "
                f"{summary['average_alcohol']}\n\n"
                "Dataset: UCI Red Wine Quality"
            )

            self.output.SetValue(message)

        except Exception as error:
            wx.MessageBox(
                str(error),
                "Dataset Error",
                wx.OK | wx.ICON_ERROR
            )

    def show_graph(self, event):
        try:
            if self.wine.data is None:
                wx.MessageBox(
                    "Please load the dataset first.",
                    "Dataset Required",
                    wx.OK | wx.ICON_INFORMATION
                )
                return

            self.wine.plot_quality()

        except Exception as error:
            wx.MessageBox(
                str(error),
                "Graph Error",
                wx.OK | wx.ICON_ERROR
            )


if __name__ == "__main__":
    app = wx.App()
    window = WineVisualizerApp()
    window.Show()
    app.MainLoop()
