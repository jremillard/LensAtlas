"""Compact zoom lens for a small camera, 6 elements, 100 to 275 mm (scaled). RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (147.47, 37.2, 10.49632),
    2: (20.18, 173.59, 12.68701),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 6.9551e-07, 4.8444e-07, -6.305e-10, -9.8964e-11, 1.3688e-12, -3.2318e-14, 4.7604e-16, -2.1231e-18),
    2: (0.0, -5.3888e-07, 1.8159e-07, 9.2717e-10, 1.4389e-10, -7.4494e-13, -1.3405e-13, 1.319e-15, 1.8495e-18),
    6: (0.0, 0.0, -9.6432e-08, 0.0, 3.8437e-10, 0.0, -1.24e-13, 0.0, 1.3914e-16),
    7: (0.0, 0.0, 1.4972e-06, 0.0, 6.6766e-10, 0.0, -5.4311e-13, 0.0, 8.4485e-16),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-230.3, 14.84, 1.51),  # 1
        (69.8, 21.59, None),
        (104.8, 31.04, 1.81),
        (220.0, d4, None),
        (0.0, -7.9, None),  # 5
        (59.5, 39.32, 1.57),
        (-122.3, 3.86, None),
        (-572.2, 28.92, 1.86),
        (1926.3, 29.88, 1.86),
        (70.2, d10, None),  # 10
        (189.9, 42.41, 1.52),
        (-259.0, 19.28, None),
        (0.0, 9.64, 1.52),
        (0.0, d14, None),  # 14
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
print(json.dumps(out))
