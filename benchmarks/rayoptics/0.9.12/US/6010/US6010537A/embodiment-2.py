"""Zoom lens, 14 elements, 22.51 to 215.46 mm, f/4.6 to 7.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d20, d27
    1: (0.836, 14.97, 7.896, 18.390244),
    2: (34.003, 6.662, 3.23, 40.300292),
    3: (58.967, 0.612, 2.219, 64.039924),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 8.44499e-06, 6.35515e-09, 2.01543e-12, -1.43964e-13, 1.7773e-15),
    19: (0.0, -4.0326e-05, 2.67105e-07, 1.25935e-09, -1.98178e-11, -4.74583e-13),
    20: (0.0, 8.21952e-05, 7.47941e-07, 7.0469e-09, 2.44507e-11, -4.77944e-13),
    24: (0.0, -5.15524e-05, -4.21636e-07, -1.89554e-09, 7.16956e-11, -1.77657e-12),
    25: (0.0, -3.25184e-05, -3.70814e-07, 2.56253e-09, -4.27163e-11, -3.13761e-13),
}  # fmt: skip


def rows(d5, d13, d20, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (88.793, 2.611, 1.8335),  # 1
        (69.117, 7.307, 1.4931),
        (2587.322, 0.1, None),
        (57.723, 4.935, 1.4931),
        (127.503, d5, None),  # 5
        (44.87, 0.85, 1.7725),
        (13.694, 6.909, None),
        (-34.456, 0.85, 1.7725),
        (423.481, 0.1, None),
        (28.647, 2.822, 1.8335),  # 10
        (-177.318, 1.954, None),
        (-22.331, 0.85, 1.7545),
        (370.501, d13, None),
        (0.0, 0.1, None),
        (14.072, 3.047, 1.4931),  # 15
        (-82.82, 0.617, None),
        (12.765, 3.75, 1.4931),
        (41.408, 1.122, None),
        (127.264, 1.319, 1.834),
        (18.577, d20, None),  # 20
        (24.782, 3.196, 1.48749),
        (-20.01, 1.5, 1.8335),
        (-35.612, 4.022, None),
        (-52.169, 3.637, 1.84666),
        (-20.109, 1.277, None),  # 25
        (-15.605, 0.85, 1.7545),
        (-183.819, d27, None),  # 27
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
