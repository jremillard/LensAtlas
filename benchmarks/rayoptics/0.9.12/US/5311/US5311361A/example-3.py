"""Zoom lens, 9 elements, 36.2 to 67.95 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d19
    1: (1.8, 18.6, 23.666388),
    2: (7.67, 9.92, 26.494961),
    3: (13.54, 1.39, 29.007652),
}


def rows(d4, d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (28.839, 1.5, 1.80518),  # 1
        (20.726, 0.3, None),
        (21.241, 7.36, 1.6425),
        (89.788, d4, None),
        (313.943, 1.2, 1.72916),  # 5
        (18.196, 2.11, None),
        (35.08, 1.04, 1.7725),
        (17.681, 2.63, None),
        (18.483, 2.76, 1.76182),
        (35.364, d10, None),  # 10
        (0.0, 1.0, None),
        (15.276, 3.35, 1.56873),
        (-23.56, 1.06, None),
        (-16.914, 1.0, 1.80518),
        (-37.483, 7.38, None),  # 15
        (-104.824, 2.42, 1.61484),
        (-20.923, 5.7, None),
        (-9.639, 1.17, 1.7725),
        (-18.946, d19, None),  # 19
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
