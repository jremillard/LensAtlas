"""Zoom projection lens, 11 elements, 16.77 to 26.75 mm, f/2.23 to 3.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.84  # no value depends on it

POSITIONS = {  # d9, d13, d21, d23
    1: (22.1, 0.5, 33.5, -0.466117),
    2: (12.05, 2.0, 38.83, -0.5617053),
    3: (4.13, 4.24, 45.03, -0.7176126),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    14: (-214.9742291, 0.0012848283, -0.00132656, 0.00042384546, -5.6868538e-05, 1.5870267e-06, 3.7294716e-07, -2.5185763e-08, -1.3218087e-09, 1.1750605e-10),
    15: (-785.6106211, 0.0012014268, -0.0014252827, 0.00047620427, -5.7657408e-05, 7.6298954e-08, 4.2102703e-07, 1.8152973e-08, -7.2324001e-09, 3.4963421e-10),
}  # fmt: skip


def rows(d9, d13, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (78.235, 5.08, 1.51633),  # 1
        (1373.58, 0.5, None),
        (45.669, 1.6, 1.6516),
        (20.418, 5.2, None),
        (88.605, 1.4, 1.7),  # 5
        (21.064, 4.29, None),
        (277.59, 3.02, 1.80518),
        (-72.151, 1.3, 1.56384),
        (39.331, d9, None),
        (62.352, 3.06, 1.7725),  # 10
        (-104.089, 25.14, None),
        (36.981, 3.97, 1.58913),
        (-32.677, d13, None),
        (-41.584, 1.5, 1.68893),
        (-56.286, 1.88, None),  # 15
        (-20.261, 1.2, 1.7552),
        (76.856, 1.17, None),
        (195.761, 3.45, 1.51633),
        (-33.611, 0.2, None),
        (-99.172, 4.13, 1.58144),  # 20
        (-19.618, d21, None),
        (0.0, 3.0, None),
        (0.0, d23, None),  # 23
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
