"""Zoom lens, 9 elements, 6.7 to 50.44 mm, f/1.85 to 2.37. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d22
    1: (0.9, 17.746, 4.933, 4.977, 1.170028),
    2: (10.436, 8.21, 3.1, 6.81, 1.170325),
    3: (17.346, 1.3, 8.41, 1.5, 1.169839),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.1107, -0.00026729, -6.621e-06, 1.2935e-07, -4.4519e-09),
    16: (-0.0823, -0.00014136, 1.3485e-07, -3.6494e-07, 1.4651e-08),
}  # fmt: skip


def rows(d5, d10, d15, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (30.2665, 1.0, 1.84666),  # 1
        (19.5937, 4.5, 1.56873),
        (317.1048, 0.15, None),
        (23.8224, 3.1, 1.60311),
        (121.3385, d5, None),  # 5
        (120.1756, 0.7, 1.7725),
        (7.4564, 2.85, None),
        (-10.1802, 0.7, 1.48749),
        (11.6269, 2.05, 1.84666),
        (88.1637, d10, None),  # 10
        (0.0, 1.4, None),
        (6.6636, 3.8641, 1.6779),
        (-67.8638, 0.15, None),
        (17.4669, 0.7, 1.84666),
        (5.983, d15, None),  # 15
        (11.1477, 2.35, 1.58913),
        (-35.3228, d17, None),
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
