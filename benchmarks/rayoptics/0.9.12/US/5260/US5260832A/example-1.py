"""Lithography lens for 436 nm, NA 0.2, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 436.0  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (290.079, 17.5, 1.69299),  # 1
    (138.498, 8.846, None),
    (507.317, 17.5, 1.71756),
    (0.0, 21.215, None),
    (-129.056, 41.301, 1.59953),  # 5
    (239.801, 39.464, 1.52613),
    (-201.485, 12.896, None),
    (0.0, 22.5, 1.52613),
    (-394.84, 1.25, None),
    (292.481, 25.0, 1.52613),  # 10
    (-610.192, 1.25, None),
    (250.061, 27.5, 1.52613),
    (-746.631, 35.913, None),
    (165.337, 39.178, 1.52613),
    (-178.43, 13.75, 1.59953),  # 15
    (103.371, 99.911, None),
    (-97.752, 10.0, 1.54529),
    (343.137, 13.691, None),
    (-341.327, 18.75, 1.71221),
    (-155.958, 35.863, None),  # 20
    (132.625, 27.5, 1.52613),
    (0.0, 1.25, None),
    (239.402, 20.0, 1.61529),
    (0.0, 1.25, None),
    (219.047, 48.519, 1.61529),  # 25
    (0.0, 7.014, None),
    (-234.923, 10.0, 1.71756),
    (259.518, 18.185, None),  # 28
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
