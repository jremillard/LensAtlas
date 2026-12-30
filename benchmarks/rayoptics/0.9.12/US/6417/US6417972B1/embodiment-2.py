"""Zoom projection lens for liquid crystal projectors, 52.12 mm setting, f/3.34. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it
DISTANCE = 4300.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (206.63, 5.29, 1.806),  # 1
    (-477.02, 0.2, None),
    (158.5, 3.0, 1.806),
    (36.81, 13.76, None),
    (35.05, 3.72, 1.805),  # 5
    (39.85, 15.04, None),
    (-51.25, 2.0, 1.52614),
    (1039.11, 3.68, 1.806),
    (-121.22, 44.83, None),
    (62.97, 4.03, 1.76443),  # 10
    (-258.44, 32.68, None),
    (-38.0, 9.0, 1.79632),
    (161.69, 11.0, 1.54751),
    (-69.17, 8.53, None),
    (-3875.38, 2.2, 1.76397),  # 15
    (106.44, 3.39, None),
    (3857.59, 6.33, 1.713),
    (-80.56, 0.2, None),
    (86.44, 8.53, 1.78848),
    (-238.24, 2.34, None),  # 20
    (0.0, 45.0, 1.5168),
    (0.0, 10.0, None),
    (0.0, 35.0, 1.71736),
    (0.0, 8.0, None),  # 24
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


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
out["f1"] = None  # this program cannot calculate it
out["f2"] = None  # this program cannot calculate it
out["f3"] = None  # this program cannot calculate it
print(json.dumps(out))
