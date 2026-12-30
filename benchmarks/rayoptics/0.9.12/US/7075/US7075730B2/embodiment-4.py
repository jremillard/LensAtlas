"""Zoom lens, 12 elements, 10.3 to 21.4 mm, f/3.5 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.51  # no value depends on it

POSITIONS = {  # d7, d13, d17, d22
    1: (25.13, 1.38, 9.6, 36.512705),
    2: (11.61, 6.93, 4.05, 45.602441),
    3: (5.8, 10.3, 0.68, 54.686982),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.33683e-05, -4.36269e-08, 7.0892e-11, -6.68556e-14, 2.91205e-17),
    5: (0.0, 3.33261e-06, -1.22229e-07, 7.17771e-11, 5.26933e-13, -1.48671e-15),
    22: (0.0, 3.27834e-05, 1.85266e-07, -2.51524e-11, -6.39785e-12, 9.28438e-14),
}  # fmt: skip


def rows(d7, d13, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (12522.667, 3.6, 1.583126),  # 1
        (18.218, 13.86, None),
        (-91.16, 1.2, 1.804),
        (18.899, 0.16, 1.52421),
        (18.224, 1.61, None),  # 5
        (21.501, 5.2, 1.805181),
        (88.24, d7, None),
        (117.682, 0.95, 1.834807),
        (15.679, 2.8, 1.51633),
        (-74.239, 0.88, None),  # 10
        (0.0, 1.68, None),
        (29.025, 2.8, 1.517417),
        (-38.262, d13, None),
        (-26.597, 0.92, 1.772499),
        (53.111, 0.2, None),  # 15
        (32.774, 5.24, 1.72825),
        (-130.858, d17, None),
        (18.247, 6.49, 1.43875),
        (-52.394, 0.15, None),
        (137.851, 1.0, 1.834),  # 20
        (13.762, 7.5, 1.48749),
        (-30.485, d22, None),  # 22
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
