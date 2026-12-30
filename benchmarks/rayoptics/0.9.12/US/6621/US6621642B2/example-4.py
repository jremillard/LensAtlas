"""Zoom lens, 4 elements, 2.6 to 7.6 mm, f/2.11 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

POSITIONS = {  # d2, d5, d9
    1: (7.362, 0.8, 0.3642791),
    2: (2.1, 2.701, 0.3790568),
    3: (0.5, 4.446, 0.3275602),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0052542, -0.00030297, 5.3519e-06, 3.333e-09),
    2: (0.0, 0.0036481, 0.00063853, -0.00013617, 4.1867e-06),
    4: (0.0, -0.0027822, -0.00018371, 1.56e-05, -9.7961e-06),
    5: (0.0, 0.012239, -0.04164, 0.074534, -0.046732),
    6: (0.0, -0.025633, 0.0056552, -0.0033719, 0.00061951),
    7: (0.0, -0.018834, -0.0010378, -0.00063473, 0.00020297),
}  # fmt: skip


def rows(d2, d5, d9):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (-2882.841, 0.9, 1.522),  # 1
        (3.64, d2, None),
        (0.0, 0.2, None),
        (3.011, 4.82, 1.6283),
        (-17.224, d5, None),  # 5
        (5.25, 0.9, 1.522),
        (7.217, 0.153, None),
        (0.0, 2.0, 1.5168),
        (0.0, d9, None),  # 9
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
