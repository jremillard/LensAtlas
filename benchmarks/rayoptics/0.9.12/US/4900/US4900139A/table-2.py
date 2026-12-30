"""Projection television lens with a thin correction lens, 6 lenses, f = 130.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10
    1: (44.87, 39.69),
    2: (48.22, 30.09),
    3: (51.78, 22.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.078e-07, -8.541e-11, 4.895e-15, -4.086e-18, 8.618e-22, -6.304e-26),
    2: (0.0, -2.154e-07, -7.388e-11, 8.12e-15, -3.506e-18, 7.248e-22, -5.796e-26),
    9: (0.0, 1.118e-06, -2.04e-10, -1.373e-13, 4.412e-17, 1.932e-20, -7.326e-24),
    10: (0.0, 1.483e-06, -3.031e-10, -8.927e-15, -3.316e-17, 3.663e-20, -8.052e-24),
}  # fmt: skip


def rows(d8, d10):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (195.212, 17.3, 1.491),  # 1
        (-1341.86, 43.34, None),
        (-255.343, 5.89, 1.689),
        (123.557, 1.03, None),
        (131.041, 28.64, 1.589),  # 5
        (-177.99, 0.2, None),
        (109.648, 30.28, 1.517),
        (-205.352, d8, None),
        (-127.299, 7.961, 1.491),
        (-211.498, d10, None),  # 10
        (-58.675, 6.0, 1.526),
        (-60.201, 7.0, 1.41),
        (0.0, -8.545684, None),  # 13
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
