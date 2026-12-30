"""Projection zoom lens, 13 elements, 28.82 to 34.44 mm, f/1.8 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d16, d21, d27
    1: (4.27, 11.15, 1.85, 11.74, 0.5, 6.012555),
    2: (3.07, 10.85, 4.76, 8.55, 2.29, 6.011981),
    3: (1.75, 8.44, 8.77, 6.0, 4.55, 6.016966),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (-7.027492, -1.183492e-06, 2.606798e-10, -5.197561e-12, 6.728677e-15),
}  # fmt: skip


def rows(d6, d11, d14, d16, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (479.991, 2.39, 1.77534),  # 1
        (-174.256, 0.15, None),
        (113.827, 1.5, 1.78),
        (28.536, 4.08, None),
        (-142.555, 1.5, 1.83417),  # 5
        (54.349, d6, None),
        (250.553, 3.4, 1.77562),
        (-52.927, 0.29, None),
        (36.084, 1.5, 1.487),
        (17.823, 4.71, 1.73822),  # 10
        (71.782, d11, None),
        (0.0, 0.0, None),
        (47.077, 2.43, 1.49198),
        (-259.854, d14, None),
        (-83.027, 1.5, 1.54337),  # 15
        (36.053, d16, None),
        (-13.389, 1.5, 1.85),
        (-47.648, 4.77, 1.76938),
        (-18.838, 0.15, None),
        (-345.897, 4.4, 1.78),  # 20
        (-37.216, d21, None),
        (84.335, 0.01, 1.5716),
        (66.832, 4.81, 1.78),
        (-96.327, 1.82, None),
        (0.0, 41.5, 1.62299),  # 25
        (0.0, 2.6, 1.51633),
        (0.0, d27, None),  # 27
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
