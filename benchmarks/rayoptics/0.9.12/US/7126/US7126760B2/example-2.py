"""Zoom lens, 15 elements, 4.628 to 36.874 mm, f/1.656 to 2.823. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.23  # no value depends on it

POSITIONS = {  # d7, d14, d22, d27, d30
    1: (1.0, 35.0, 12.4, 2.0, 3.388861),
    2: (27.8, 8.2, 9.141, 5.259, 3.389001),
    3: (31.5, 4.5, 9.667, 5.259, 2.863772),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (1.19362, 3.38265e-05, 1.2921e-07, -5.83703e-10),
    11: (1.19362, -3.38265e-05, -1.2921e-07, 5.83703e-10),
    16: (-0.132081, -1.36623e-05, -1.84002e-08, 0.0),
    17: (-0.132081, 1.36623e-05, 1.84002e-08, 0.0),
    26: (-1.40836, -3.04113e-05, 8.76971e-08, 0.0),
    27: (-1.40836, 3.04113e-05, -8.76971e-08, 0.0),
}  # fmt: skip


def rows(d7, d14, d22, d27, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (-325.774, 2.5, 1.84665),  # 1
        (68.993, 7.85, 1.49699),
        (-149.075, 0.2, None),
        (91.846, 4.7, 1.806),
        (-715.534, 0.2, None),  # 5
        (41.916, 5.3, 1.83499),
        (109.233, d7, None),
        (109.233, 1.0, 1.83499),
        (9.832, 6.0, None),
        (-22.69, 1.35, 1.60602),  # 10
        (22.69, 1.35, None),
        (25.818, 3.6, 1.84665),
        (-25.818, 1.0, 1.83401),
        (0.0, d14, None),
        (0.0, 2.5, None),  # 15
        (24.702, 3.0, 1.5145),
        (-24.702, 0.8, None),
        (0.0, 1.05, 1.80518),
        (60.0, 3.5, None),
        (-23.127, 1.0, 1.6968),  # 20
        (23.127, 1.8, 1.84665),
        (0.0, d22, None),
        (28.398, 3.0, 1.48749),
        (-28.398, 1.0, 1.84665),
        (54.75, 1.0, None),  # 25
        (14.961, 4.5, 1.5145),
        (-14.961, d27, None),
        (0.0, 20.0, 1.58913),
        (0.0, 3.0, 1.51633),
        (0.0, d30, None),  # 30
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
