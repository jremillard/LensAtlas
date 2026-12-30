"""Lithography lens for the i line (365 nm), NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.01  # nm
STOP = 35
EPD = 1.0  # no value depends on it
DISTANCE = 89.000045  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (1144.7585, 27.410849, 1.612652),  # 1
    (271.2553, 10.984919, None),
    (600.62206, 28.621843, 1.615481),
    (-458.3107, 0.5, None),
    (802.26191, 26.586853, 1.615481),  # 5
    (-500.79596, 0.5, None),
    (137.46683, 27.212316, 1.615481),
    (128.42807, 18.422219, None),
    (304.5983, 48.320418, 1.488581),
    (-307.99411, 0.5, None),  # 10
    (0.0, 36.037927, 1.615481),
    (112.34253, 16.69509, None),
    (0.0, 18.0, 1.612652),
    (152.8543, 26.508704, None),
    (-115.84894, 34.815296, 1.612652),  # 15
    (0.0, 16.539737, None),
    (-182.51423, 27.991098, 1.612652),
    (-165.54155, 0.5, None),
    (-360.03006, 19.630299, 1.615481),
    (-245.77406, 0.5, None),  # 20
    (824.17251, 45.272308, 1.615481),
    (-229.8203, 0.5, None),
    (233.8899, 28.000523, 1.615481),
    (596.10936, 15.965497, None),
    (231.00726, 36.707058, 1.612652),  # 25
    (1081.78053, 34.33876, None),
    (2114.89816, 31.969716, 1.612652),
    (120.56227, 29.239386, None),
    (-151.35103, 25.461456, 1.612652),
    (0.0, 17.776209, None),  # 30
    (-125.38009, 26.88832, 1.612652),
    (0.0, 4.82807, None),
    (-684.88593, 30.546295, 1.488581),
    (-163.57141, 18.0, None),
    (0.0, 18.0, None),  # 35
    (0.0, 28.453016, 1.615481),
    (-314.79828, 0.5, None),
    (579.45101, 33.296714, 1.615481),
    (-516.1663, 0.5, None),
    (310.62515, 37.078372, 1.615481),  # 40
    (-949.5107, 6.479626, None),
    (-474.79775, 18.0, 1.612652),
    (243.02728, 0.5, None),
    (229.41587, 35.370733, 1.615481),
    (0.0, 0.5, None),  # 45
    (173.10205, 35.489139, 1.488581),
    (899.47206, 0.5, None),
    (115.90429, 33.487865, 1.488581),
    (279.51689, 4.712235, None),
    (496.73061, 18.0, 1.612652),  # 50
    (76.07079, 7.772481, None),
    (103.10498, 27.164383, 1.488581),
    (0.0, 3.991213, None),
    (0.0, 27.634734, 1.612652),
    (98.69663, 0.5, None),  # 55
    (67.53524, 21.798277, 1.612652),
    (0.0, 19.499948, None),  # 57
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
