"""Projection zoom lens, 8 elements, 1 to 1.15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d9, d14, d16
    1: (0.129, 0.218, 0.6197631),
    2: (0.716, 0.117, 0.6199179),
    3: (0.97, 0.067, 0.6198738),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (52.0161, -0.0479914, 0.645236, -1.07058, 2.09922, -2.50935, 0.887294, 1.5144, 0.0211514, -7.31635, 12.0118, -5.27243, -4.77057, 5.77054, -1.48087),
    2: (90.7458, -0.0509153, 0.381013, 0.91908, -2.18988, -14.8984, 83.0144, -159.543, 90.2026, 144.943, -305.249, 258.477, -147.821, 75.0697, -22.9991),
    10: (0.0, 0.0, -0.0283917, 0.00364681, 0.0287576, 0.657389, 0.11334, -1.17478, -1.3495, 1.39867, 5.39309, 0.436768, -9.1998, -3.16916, 9.72641),
    11: (0.0, 0.0, 0.152188, -0.123676, 0.475817, 0.191484, -0.281423, -0.317392, 0.314209, 1.02496, 1.0826, -1.52398, -4.52844, 1.59147, 6.33833),
}  # fmt: skip


def rows(d9, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-13.079, 0.254, 1.491),  # 1
        (-7.672, 0.263, None),
        (-1.7, 0.061, 1.5317),
        (0.93, 1.1, None),
        (2.338, 0.206, 1.7234),  # 5
        (-4.822, 1.85, None),
        (53.692, 0.288, 1.5891),
        (-0.934, 0.056, 1.8467),
        (-1.884, d9, None),
        (-2.429, 0.152, 1.491),  # 10
        (-1.969, 0.127, None),
        (-2.415, 0.066, 1.5317),
        (1.182, 0.632, 1.623),
        (-1.381, d14, None),
        (0.0, 1.336, 1.5163),  # 15
        (0.0, d16, None),  # 16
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
