"""Zoom projection lens, 10 elements, 26.05 to 32.45 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d14, d18, d22
    1: (13.58, 8.67, 1.0, 34.0, 0.047852),
    2: (12.66, 4.76, 3.26, 36.57, 0.041902),
    3: (12.25, 0.8, 5.71, 38.49, 0.023427),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 3.1677e-06, -8.707e-09, 1.5563e-11, -9.508e-15),
    4: (0.0, 4.1576e-07, -1.7513e-08, 6.1085e-12, -5.5556e-14),
    15: (0.0, -9.01e-06, -8.5555e-09, -7.2886e-10, -4.6879e-13),
    16: (0.0, -3.4934e-06, 2.8671e-08, -1.5456e-09, 4.2795e-12),
}  # fmt: skip


def rows(d6, d8, d14, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (68.098, 3.1, 1.81031),  # 1
        (134.757, 0.19, None),
        (64.328, 1.9, 1.73201),
        (21.111, 7.65, None),
        (-401.365, 1.5, 1.68051),  # 5
        (29.125, d6, None),
        (121.218, 3.45, 1.83874),
        (-136.618, d8, None),
        (33.545, 6.4, 1.81031),
        (-128.559, 7.91, None),  # 10
        (-33.122, 1.2, 1.76785),
        (32.923, 6.1, None),
        (67.256, 5.4, 1.77582),
        (-30.515, d14, None),
        (34.694, 4.35, 1.74651),  # 15
        (-218.962, 0.48, None),
        (-1244.584, 1.2, 1.70386),
        (22.582, d18, None),
        (30.0, 14.0, 1.51852),
        (-120.0, 4.88, None),  # 20
        (0.0, 3.0, 1.48897),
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
