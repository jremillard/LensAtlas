"""Zoom lens, 6 elements, 5.6 to 21.2 mm, f/2.95 to 5.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.28  # no value depends on it

POSITIONS = {  # d2, d9, d15
    1: (27.324, 1.0, 0.9989378),
    2: (5.086, 13.487, 0.9985252),
    3: (2.21, 19.631, 0.9990375),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00064385, 2.0445e-05, -2.2702e-07, 7.9381e-10),
    2: (0.0, -0.0010137, 9.0231e-06, 4.926e-07, -1.0596e-08),
    5: (0.0, -0.00061443, 4.0451e-05, -3.8476e-06, 1.8991e-07),
    6: (0.0, -0.00028745, 5.8066e-05, -5.4298e-06, 2.7306e-07),
    12: (0.0, 0.00065072, -0.00030424, 2.8044e-05, -1.2221e-06),
    13: (0.0, 0.0027656, -0.00045141, 3.3907e-05, -1.2549e-06),
}  # fmt: skip


def rows(d2, d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-39.852, 1.2, 1.4931),  # 1
        (7.943, d2, None),
        (9.089, 2.617, 1.7545),
        (-26.827, 1.22, None),
        (-45.076, 0.8, 1.84666),  # 5
        (18.718, 1.188, None),
        (0.0, 8.466, None),
        (19.274, 1.71, 1.76213),
        (-79.564, d9, None),
        (19.602, 0.8, 1.7985),  # 10
        (6.499, 0.1, None),
        (5.624, 3.076, 1.5251),
        (67.25, 1.0, None),
        (0.0, 2.0, 1.5168),
        (0.0, d15, None),  # 15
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
