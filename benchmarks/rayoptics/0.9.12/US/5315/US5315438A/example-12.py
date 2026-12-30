"""Zoom lens, 8 elements, 7.73 to 19.65 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d8, d10, d22
    1: (0.763, 0.8, 7.981, 1.160391),
    2: (4.869, 1.75, 2.925, 1.160486),
    3: (7.994, 0.8, 0.75, 1.160604),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.0, -0.0006915, -3.6397e-05, -7.0931e-07),
    16: (0.0, -0.00034372, 5.6876e-06, 1.8989e-05),
}  # fmt: skip


def rows(d4, d8, d10, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (13.9767, 0.9, 1.84666),  # 1
        (9.7971, 0.2, None),
        (10.0438, 4.1835, 1.6968),
        (227.2647, d4, None),
        (209.6798, 0.7, 1.6968),  # 5
        (8.7851, 1.206, None),
        (-13.6756, 0.7, 1.617),
        (12.3656, d8, None),
        (201.0213, 1.4, 1.84666),
        (-28.0333, d10, None),  # 10
        (0.0, 0.9, None),
        (4.7487, 2.4714, 1.72),
        (-49.1209, 0.9307, None),
        (13.8198, 0.8, 1.80518),
        (3.0082, 0.4048, None),  # 15
        (4.1855, 2.7, 1.6935),
        (18.5593, 1.4745, None),
        (0.0, 1.2, 1.51633),
        (0.0, 3.3, 1.54771),
        (0.0, 0.375, None),  # 20
        (0.0, 0.45, 1.51633),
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
