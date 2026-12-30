"""Zoom lens, 12 elements, 1 to 31.95 mm, f/1.65 to 3.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d14, d21, d26
    1: (0.27, 10.82, 4.6, 2.217518),
    2: (8.88, 2.21, 2.44, 4.385536),
    3: (10.77, 0.32, 4.8, 2.034234),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (2.43687, 0.00106494, 0.000161941, -2.0675e-05, 5.70981e-06),
    24: (-6.52187, -0.00024631, -0.000112363, 0.000129821, -6.82885e-05),
}  # fmt: skip


def rows(d6, d14, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (30.575, 0.44, 1.84666),  # 1
        (9.247, 0.06, None),
        (9.301, 1.5, 1.603112),
        (-78.48, 0.05, None),
        (9.944, 0.82, 1.834),  # 5
        (36.274, d6, None),
        (4.67, 0.2, 1.772499),
        (1.519, 1.02, None),
        (-5.229, 0.17, 1.772499),
        (4.735, 0.05, None),  # 10
        (3.086, 0.65, 1.84666),
        (-26.842, 0.0, None),
        (-7.296, 0.17, 1.882997),
        (348.989, d14, None),
        (0.0, 0.35, None),  # 15
        (9.665, 0.8, 1.583126),
        (-6.913, 0.05, None),
        (8.764, 0.62, 1.603112),
        (-9.686, 0.16, None),
        (-4.597, 0.2, 1.834807),  # 20
        (78.14, d21, None),
        (3.922, 0.17, 1.805181),
        (2.273, 0.9, 1.583126),
        (-6.595, 1.15, None),
        (0.0, 0.87, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
