"""Zoom lens, 14 elements, 102.5 to 292 mm, f/6.2 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d19, d25
    1: (4.475, 27.726, 24.762, 38.157651),
    2: (56.3, 0.5, 0.999, 86.345409),
}

ASPHERES = {  # surface: K, A4
    10: (0.0, -3.3318e-06),
    11: (0.0, -4.4033e-06),
}  # fmt: skip


def rows(d6, d12, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (102.431, 2.5, 1.84666),  # 1
        (67.342, 0.01, 1.514),
        (67.342, 6.49, 1.5168),
        (-391.725, 0.2, None),
        (69.035, 4.6, 1.51823),  # 5
        (196.318, d6, None),
        (-54.803, 1.6, 1.713),
        (49.655, 3.85, None),
        (625.223, 3.0, 1.7552),
        (-65.24, 0.6, None),  # 10
        (120.803, 1.517, 1.51728),
        (345.996, d12, None),
        (0.0, 1.8, None),
        (101.67, 1.7, 1.84666),
        (36.364, 3.06, None),  # 15
        (53.454, 3.6, 1.5168),
        (-85.227, 0.5, None),
        (63.24, 4.8, 1.5168),
        (-44.146, d19, None),
        (-543.709, 1.7, 1.7545),  # 20
        (38.363, 1.95, None),
        (-131.977, 3.59, 1.67339),
        (-21.846, 0.01, 1.514),
        (-21.846, 1.7, 1.7545),
        (-412.055, d25, None),  # 25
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
print(json.dumps(out))
