"""Lithography lens for 248 nm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 31  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 110.356  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-597.3748, 25.242, 1.5084),  # 1
    (-200.9166, 0.911, None),
    (196.2951, 67.818, 1.5084),
    (-409.7939, 0.844, None),
    (529.6446, 6.007, 1.5084),  # 5
    (181.3119, 14.179, None),
    (-356.9113, 6.776, 1.5084),
    (259.7156, 29.718, None),
    (-1951.4288, 11.249, 1.5084),
    (224.0588, 33.845, None),  # 10
    (-80.3909, 11.233, 1.5084),
    (559.5923, 8.464, None),
    (7435.86, 38.209, 1.5084),
    (-154.1071, 0.867, None),
    (578.7376, 41.988, 1.5084),  # 15
    (-221.7634, 0.86, None),
    (520.2543, 27.091, 1.5084),
    (-580.881, 0.86, None),
    (434.8497, 21.591, 1.5084),
    (-1469.6787, 0.86, None),  # 20
    (203.8777, 23.215, 1.5084),
    (822.6243, 71.754, None),
    (-778.1701, 8.174, 1.5084),
    (100.2296, 24.584, None),
    (-182.288, 10.755, 1.5084),  # 25
    (332.2997, 53.448, None),
    (-72.2384, 11.056, 1.5084),
    (2288.1473, 11.5, None),
    (-297.2735, 22.609, 1.5084),
    (-139.2217, 1.289, None),  # 30
    (-5373.4418, 36.531, 1.5084),
    (-145.1851, 0.86, None),
    (638.7734, 54.278, 1.5084),
    (-341.527, 0.86, None),
    (247.9732, 26.877, 1.5084),  # 35
    (1983.1986, 0.86, None),
    (160.137, 28.237, 1.5084),
    (339.1395, 0.862, None),
    (106.1048, 70.038, 1.5084),
    (73.3426, 54.566, None),  # 40
    (44.7083, 16.217, 1.5084),
    (95.4941, 12.459, None),  # 42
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
