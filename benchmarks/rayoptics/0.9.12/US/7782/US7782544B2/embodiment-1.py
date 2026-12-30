"""Zoom lens, 12 elements, 4.84 to 46.53 mm, f/1.85 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d13, d20, d23, d25
    1: (0.6, 15.91, 4.66, 5.6, 1.043687),
    2: (13.46, 3.05, 2.12, 8.14, 1.033229),
    3: (15.73, 0.78, 5.81, 4.45, 1.021815),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.19147, -0.00012085, -8.6863e-07, 1.3601e-08, -2.889e-10),
}  # fmt: skip


def rows(d5, d13, d20, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (44.21, 1.1, 1.84666),  # 1
        (21.67, 4.36, 1.60311),
        (-206.338, 0.17, None),
        (18.632, 2.64, 1.7725),
        (51.168, d5, None),  # 5
        (36.639, 0.6, 1.84666),
        (6.127, 2.03, None),
        (-15.346, 0.6, 1.7725),
        (15.346, 1.7, None),
        (14.363, 2.2, 1.84666),  # 10
        (-11.482, 0.08, None),
        (-10.208, 0.6, 1.7725),
        (46.394, d13, None),
        (8.901, 2.19, 1.6935),
        (164.324, 1.26, None),  # 15
        (0.0, 2.15, None),
        (17.939, 0.6, 1.84666),
        (7.672, 0.48, None),
        (15.794, 1.35, 1.60311),
        (-127.786, d20, None),  # 20
        (12.124, 2.75, 1.713),
        (-8.931, 0.6, 1.84666),
        (-42.572, d23, None),
        (0.0, 2.4, 1.51633),
        (0.0, d25, None),  # 25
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
