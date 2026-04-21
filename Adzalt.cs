using System;
using System.Windows.Forms;

namespace AdzaltVault
{
    class Program
    {
        [STAThread]
        static void Main()
        {
            Application.EnableVisualStyles();
            Form form = new Form();
            form.Text = "Adzalt Vault 4.0";
            form.Width = 400;
            form.Height = 300;
            form.BackColor = System.Drawing.Color.Black;

            Label lbl = new Label();
            lbl.Text = "تطبيق حقيقي تم بناؤه بدون تحميل أي لغة!";
            lbl.ForeColor = System.Drawing.Color.Cyan;
            lbl.AutoSize = true;
            lbl.Location = new System.Drawing.Point(50, 100);
            form.Controls.Add(lbl);

            Application.Run(form);
        }
    }
}