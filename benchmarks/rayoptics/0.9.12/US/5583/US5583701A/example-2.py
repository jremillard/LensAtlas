"""Zoom lens, 16 elements, 35.717 to 74.475 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d22, d28, d32
    1: (1.326, 12.243, 11.588, 1.443, 47.254754),
    2: (9.257, 5.914, 5.643, 15.772, 47.253379),
    3: (16.471, 1.352, 1.463, 25.721, 47.254399),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    26: (0.0, 1.8137e-09, 1.4884e-11, -4.849e-14, -7.4448e-16),
}  # fmt: skip


def rows(d5, d15, d22, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (176.7668, 2.0549, 1.84666),  # 1
        (77.29, 6.8326, 1.6968),
        (-293.462, 0.0843, None),
        (38.0726, 5.1178, 1.497),
        (74.4884, d5, None),  # 5
        (61.5341, 1.7053, 1.83481),
        (19.6471, 4.5023, None),
        (188.3594, 1.8519, 1.7432),
        (32.0414, 0.3775, None),
        (27.1881, 3.0843, 1.84666),  # 10
        (41.2804, 3.6191, None),
        (-28.2995, 1.7337, 1.6779),
        (-387.5111, 0.1002, None),
        (124.3376, 2.6702, 1.80518),
        (-68.3354, d15, None),  # 15
        (0.0, 0.9616, None),
        (143.0486, 2.4698, 1.83481),
        (-126.3356, 0.0877, None),
        (80.9273, 2.773, 1.863),
        (-1849.3583, 3.1786, None),  # 20
        (-33.5197, 1.7435, 1.80518),
        (-96.8402, d22, None),
        (55.6734, 4.5137, 1.83481),
        (-143.5572, 2.9238, None),
        (2041.749, 2.0717, 1.80518),  # 25
        (38.2991, 2.6238, None),
        (635.9022, 3.7802, 1.7432),
        (-47.7137, d28, None),
        (113.3607, 5.1207, 1.713),
        (-68.8494, 1.8242, None),  # 30
        (-43.8093, 1.8209, 1.80518),
        (-88.4059, d32, None),  # 32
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
