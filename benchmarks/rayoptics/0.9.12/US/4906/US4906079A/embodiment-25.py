"""Zoom lens, 8 elements, 9 to 50 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.45  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19
    1: (0.2, 1.5, 44.923, 11.99989),
    2: (25.761, 12.99, 7.872, 11.9999),
    3: (40.95, 1.5, 4.173, 11.99985),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.3854, -1.415e-05, -3.1479e-07, 5.4335e-09),
    17: (-1.2792, 3.7765e-05, -2.0596e-06, 6.1381e-08),
}  # fmt: skip


def rows(d4, d8, d10, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (55.5187, 1.9286, 1.76182),  # 1
        (32.2957, 1.2036, None),
        (33.9371, 11.0, 1.726),
        (-1560.0207, d4, None),
        (61.7642, 1.5869, 1.51633),  # 5
        (16.6743, 6.7, None),
        (-29.0782, 0.8891, 1.48749),
        (32.3847, d8, None),
        (53.5427, 2.5921, 1.84666),
        (134.3113, d10, None),  # 10
        (0.0, 1.8313, None),
        (18.3673, 4.8176, 1.834),
        (-99.426, 4.0269, None),
        (-14.4882, 1.3794, 1.76182),
        (12.7882, 0.401, None),  # 15
        (13.0966, 4.8312, 1.72916),
        (-11.9825, 1.0, None),
        (0.0, 5.3, 1.51633),
        (0.0, d19, None),  # 19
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
