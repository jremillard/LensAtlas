"""Zoom lens, 10 elements, 39 to 107 mm, f/4.2 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d13, d19
    1: (2.3824, 4.116, 13.7933, 7.36424),
    2: (11.7053, 2.3894, 6.197, 25.626622),
    3: (17.1107, 1.3753, 1.8057, 46.35685),
}


def rows(d4, d7, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (23.7779, 1.3, 1.80518),  # 1
        (16.9083, 0.5, None),
        (16.6118, 3.0, 1.62041),
        (68.217, d4, None),
        (-19.9423, 1.0, 1.77279),  # 5
        (17.3292, 2.5, 1.75692),
        (-68.9474, d7, None),
        (0.0, 1.0, None),
        (-515.1143, 2.0, 1.62041),
        (-26.8403, 0.1, None),  # 10
        (50.7926, 3.0, 1.5186),
        (-12.1065, 1.0, 1.78472),
        (-21.2426, d13, None),
        (-36.6, 2.6, 1.78472),
        (-17.6696, 1.3, None),  # 15
        (-17.913, 1.3, 1.77279),
        (-198.7126, 4.0, None),
        (-16.8705, 1.2, 1.67025),
        (-52.3365, d19, None),  # 19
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
