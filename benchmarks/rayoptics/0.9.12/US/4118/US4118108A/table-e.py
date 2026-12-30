"""Projector zoom lens f/1.3, 1.83 times zoom, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d4, d14
    1: (0.136, 2.229, 0.4128),
    2: (2.009, 0.355, 0.4285),
}


def rows(d2, d4, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (3.744, 0.191, 1.504),  # 1
        (66.833, d2, None),
        (-6.041, 0.09, 1.651),
        (2.966, d4, None),
        (1.393, 0.22, 1.603),  # 5
        (-6.636, 0.006, None),
        (0.765, 0.313, 1.641),
        (4.015, 0.116, None),
        (-3.253, 0.317, 1.805),
        (-1.012, 0.006, None),  # 10
        (-1.012, 0.064, 1.762),
        (0.415, 0.181, None),
        (0.675, 0.194, 1.788),
        (-2.559, d14, None),  # 14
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
