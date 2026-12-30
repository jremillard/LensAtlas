"""Zoom lens, 11 elements, 30.796 to 78.43 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d20
    1: (9.9437, 8.820329),
    2: (4.6937, 28.127342),
    3: (1.6637, 56.50738),
}


def rows(d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (44.83, 1.5, 1.84042),  # 1
        (12.568, 2.8, None),
        (17.853, 4.8, 1.65128),
        (-87.166, 2.5, None),
        (-18.522, 4.2, 1.79631),  # 5
        (-24.442, 1.3, None),
        (75.646, 1.0, 1.79631),
        (12.252, 5.2, 1.58267),
        (-54.987, 1.2, None),
        (99.504, 4.6, 1.50137),  # 10
        (-8.938, 2.0, 1.80518),
        (-13.341, 2.49, None),
        (-83.756, 1.2, 1.62536),
        (-45.843, d14, None),
        (-56.714, 2.8, 1.72342),  # 15
        (-17.838, 1.9, None),
        (-18.646, 1.2, 1.86994),
        (-176.125, 4.0, None),
        (-12.175, 1.3, 1.59319),
        (-50.151, d20, None),  # 20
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
