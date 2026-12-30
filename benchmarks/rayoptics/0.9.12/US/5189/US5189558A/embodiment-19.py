"""Zoom lens, 9 elements, 6.7 to 50.44 mm, f/1.8 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.34  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d22
    1: (1.0, 17.978, 6.53, 2.747, 1.26025),
    2: (10.876, 8.103, 3.723, 5.555, 1.259276),
    3: (17.778, 1.2, 7.277, 2.0, 1.260984),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.00044224, -1.7987e-06, -1.1666e-07),
}  # fmt: skip


def rows(d5, d10, d15, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (43.7901, 1.2, 1.80518),  # 1
        (23.2327, 6.17, 1.60311),
        (-96.6864, 0.15, None),
        (18.6501, 2.59, 1.60311),
        (31.359, d5, None),  # 5
        (27.2301, 0.9, 1.65844),
        (6.9714, 3.5, None),
        (-9.1811, 0.8, 1.60311),
        (9.1811, 2.3, 1.80518),
        (65.7228, d10, None),  # 10
        (0.0, 1.4, None),
        (7.3212, 5.453, 1.58913),
        (-18.0242, 0.15, None),
        (11.8864, 0.8, 1.84666),
        (5.6861, d15, None),  # 15
        (9.4173, 2.7, 1.56873),
        (297.2498, d17, None),
        (0.0, 1.6, 1.51633),
        (0.0, 4.4, 1.54771),
        (0.0, 0.5, None),  # 20
        (0.0, 0.6, 1.48749),
        (0.0, d22, None),  # 22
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
