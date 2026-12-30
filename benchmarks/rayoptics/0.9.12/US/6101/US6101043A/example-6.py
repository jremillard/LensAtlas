"""Zoom lens, 9 elements, 5.3 to 15.3 mm, f/3.75 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d10, d14, d18, d20
    1: (0.6, 6.518, 3.328, 0.6, 2.479995),
    2: (3.95, 3.168, 2.36, 1.568, 2.52417),
    3: (6.618, 0.5, 1.783, 2.145, 2.551441),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -0.00093462, 0.00016333, -6.2263e-06, 0.0, 0.0),
    8: (0.0, -0.0015378, 0.00015463, -5.743e-06, 0.0, 0.0),
    12: (0.0, -0.00036978, -0.00050889, 0.0003129, -5.5754e-05, 0.0),
    14: (0.0, 0.0037389, -0.00010426, 0.00055997, -8.1568e-05, 0.0),
    15: (0.0, -0.0027883, -0.00013786, -3.0248e-05, 5.4205e-06, -5.799e-07),
    16: (0.0, 0.00081443, -0.00014194, -8.0358e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d14, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (13.02, 0.75, 1.84666),  # 1
        (7.963, 0.269, None),
        (8.178, 3.014, 1.7725),
        (155.044, d4, None),
        (806.822, 0.55, 1.7725),  # 5
        (5.025, 1.349, None),
        (-20.229, 0.6, 1.7725),
        (6.666, 0.105, None),
        (7.156, 1.26, 1.84666),
        (0.0, d10, None),  # 10
        (0.0, 0.5, None),
        (3.179, 1.428, 1.7725),
        (10.09, 0.519, 1.84666),
        (3.914, d14, None),
        (6.243, 3.0, 1.51728),  # 15
        (-5.478, 0.1, None),
        (-12.214, 0.6, 1.70146),
        (715.61, d18, None),
        (0.0, 3.4, 1.5168),
        (0.0, d20, None),  # 20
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
