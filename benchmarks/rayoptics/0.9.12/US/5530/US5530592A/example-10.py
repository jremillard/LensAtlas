"""Zoom lens, 12 elements, 1 to 12.65 mm, f/1.8 to 1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d16, d26
    1: (0.17, 6.38, 2.11, 0.743267),
    2: (3.81, 1.96, 2.05, 1.589176),
    3: (6.23, 0.33, 2.11, 0.739255),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.02597, -0.0009137, 0.0001986, -0.0001129, -1.168e-05),
}  # fmt: skip


def rows(d6, d12, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (35.975, 0.391, 1.80518),  # 1
        (8.396, 0.272, None),
        (11.644, 1.13, 1.6968),
        (-37.605, 0.043, None),
        (6.4, 1.195, 1.6968),  # 5
        (60.254, d6, None),
        (8.615, 0.173, 1.883),
        (1.785, 0.823, None),
        (-3.019, 0.152, 1.6968),
        (3.112, 0.217, None),  # 10
        (3.676, 0.5, 1.84666),
        (-16.603, d12, None),
        (0.0, 1.413, None),
        (5.119, 1.043, 1.60342),
        (-3.506, 0.195, 1.883),  # 15
        (-46.563, d16, None),
        (58.011, 0.434, 1.51633),
        (-5.449, 0.032, None),
        (7.785, 0.195, 1.80518),
        (2.794, 0.869, 1.48749),  # 20
        (-14.358, 0.032, None),
        (3.399, 0.434, 1.48749),
        (23.023, 0.869, None),
        (0.0, 0.543, 1.51633),
        (0.0, 3.26, 1.60342),  # 25
        (0.0, d26, None),  # 26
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
