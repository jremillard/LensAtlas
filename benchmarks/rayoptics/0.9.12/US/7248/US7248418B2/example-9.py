"""Zoom lens, 6 elements, 5.93 to 11.87 mm, f/2.64 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d12, d14, d16
    1: (6.49, 3.69, 1.0, 0.597722),
    2: (4.5, 1.84, 4.84, 0.588844),
    3: (0.5, 0.49, 10.19, 0.601748),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-48.1713, -0.00097398, 5.78651e-05, -2.13889e-06, 4.60793e-08),
    7: (-755840.0, -0.000677442, -6.21837e-05, -5.42421e-05, 1.10957e-05),
    14: (2.99027, -0.00240642, 3.74033e-05, -3.472e-05, -1.26362e-06),
}  # fmt: skip


def rows(d5, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (12.912, 0.8, 1.696797),  # 1
        (6.375, 2.5, None),
        (0.0, 8.5, 1.49171),
        (0.0, 1.0, 1.49171),
        (-17.336, d5, None),  # 5
        (0.0, 0.7, None),
        (322.434, 1.7, 1.49171),
        (-8.961, 0.15, None),
        (17.52, 3.2, 1.84666),
        (7.208, 0.1, None),  # 10
        (10.962, 1.8, 1.696797),
        (-6.532, d12, None),
        (41.137, 0.8, 1.806098),
        (5.701, d14, None),
        (0.0, 0.6, 1.806098),  # 15
        (0.0, d16, None),  # 16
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
