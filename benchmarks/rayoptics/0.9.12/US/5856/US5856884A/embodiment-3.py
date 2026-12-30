"""Lithography lens for the i line (365 nm), NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.01  # nm
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 80.00014  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (1200.16735, 20.0, 1.612624),  # 1
    (252.41918, 13.282155, None),
    (1104.74961, 27.351074, 1.666366),
    (-365.57759, 0.5, None),
    (219.67445, 32.940214, 1.612624),  # 5
    (5729.73719, 0.5, None),
    (388.77096, 18.0, 1.612624),
    (181.66356, 19.48965, None),
    (1349.18106, 18.0, 1.612624),
    (-2044.04086, 0.5, None),  # 10
    (198.90454, 37.815325, 1.511828),
    (-459.97146, 0.5, None),
    (0.0, 18.0, 1.580134),
    (-650.00004, 0.5, None),
    (763.62731, 20.0, 1.627412),  # 15
    (108.34527, 22.926117, None),
    (-307.51712, 20.0, 1.666366),
    (144.34559, 26.633043, None),
    (-118.58168, 21.210283, 1.579185),
    (-8538.65481, 9.508418, None),  # 20
    (-265.30059, 20.866736, 1.635997),
    (-165.62349, 0.5, None),
    (-1067.67661, 22.462453, 1.627412),
    (-274.49428, 0.5, None),
    (538.06942, 39.47286, 1.627412),  # 25
    (-225.30578, 0.5, None),
    (258.18195, 21.735702, 1.627412),
    (662.58366, 0.5, None),
    (132.6686, 31.523872, 1.579185),
    (116.89581, 20.763288, None),  # 30
    (175.02197, 18.0, 1.666366),
    (113.97791, 24.863797, None),
    (-169.15711, 20.0, 1.535754),
    (304.15087, 27.260887, None),
    (-92.35728, 20.0, 1.635997),  # 35
    (-3073.10584, 1.833528, None),
    (-1151.88372, 32.916869, 1.511828),
    (-132.10553, 20.972258, None),
    (0.0, 22.125721, None),
    (-2004.64763, 26.235466, 1.612624),  # 40
    (-288.59787, 0.5, None),
    (791.53026, 29.409015, 1.612624),
    (-500.61734, 0.5, None),
    (351.4834, 36.742532, 1.612624),
    (-617.89501, 7.544922, None),  # 45
    (-347.22007, 20.0, 1.619287),
    (651.25811, 0.5, None),
    (304.69319, 36.348688, 1.627412),
    (-803.84837, 0.5, None),
    (196.85399, 28.530844, 1.511828),  # 50
    (561.63983, 0.5, None),
    (108.36027, 38.621401, 1.511828),
    (410.94509, 2.669656, None),
    (631.41884, 20.0, 1.635997),
    (67.6253, 9.572511, None),  # 55
    (105.06548, 25.956009, 1.511828),
    (-554.39834, 4.262811, None),
    (-449.23764, 19.592881, 1.635997),
    (79.87513, 0.5, None),
    (59.26629, 21.558875, 1.635997),  # 60
    (-2130.8675, 15.49998, None),  # 61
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
