"""Zoom lens, 17 elements, 82 to 196 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d15, d20, d30
    1: (2.2927, 26.6315, 17.889, 54.09964),
    2: (38.3507, 3.2057, 5.2568, 54.10051),
}


def rows(d8, d15, d20, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (99.869, 2.0, 1.79504),  # 1
        (75.701, 11.0, 1.49782),
        (-491.834, 11.692, None),
        (79.943, 3.5, 1.80458),
        (71.402, 10.0, 1.49782),  # 5
        (427.132, 0.9461, None),
        (454.516, 3.0, 1.6968),
        (175.947, d8, None),
        (-333.681, 2.0, 1.56384),
        (47.073, 5.0, None),  # 10
        (-94.026, 2.0, 1.64),
        (40.612, 5.6, 1.7847),
        (-2194.651, 2.5, None),
        (-70.512, 2.5, 1.64),
        (228.02, d15, None),  # 15
        (178.994, 5.0, 1.51835),
        (-98.312, 0.2, None),
        (234.812, 7.0, 1.56384),
        (-42.14, 2.3, 1.75692),
        (-132.926, d20, None),  # 20
        (34.737, 7.0, 1.49782),
        (271.303, 0.2, None),
        (46.041, 5.0, 1.56384),
        (109.813, 1.0, None),
        (163.061, 3.0, 1.75692),  # 25
        (36.707, 19.22, None),
        (73.355, 5.5, 1.59507),
        (-90.783, 5.26, None),
        (-30.751, 3.0, 1.79668),
        (-60.914, d30, None),  # 30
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
