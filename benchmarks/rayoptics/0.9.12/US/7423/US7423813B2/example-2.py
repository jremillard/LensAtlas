"""Zoom lens, 7 elements, 6.77 to 32.91 mm, f/2.8 to 6.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.34  # no value depends on it

POSITIONS = {  # d2, d6, d12, d14
    1: (1.0, 14.22, 4.38, 2.04),
    2: (4.21, 5.51, 4.45, 5.97),
    3: (8.28, 0.7, 4.5, 12.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.00053065, -1.94598e-05, 4.18498e-07, -2.70943e-08),
    8: (-0.057, -0.000457613, -2.98302e-06, -1.04928e-06, 0.0),
    9: (-246.372, -2.44514e-05, 1.42024e-05, -2.23737e-06, 6.04441e-08),
    13: (-6.84, -0.0207073, 0.001755, -0.000253861, 2.1531e-05),
    14: (7.392, -0.00471194, 0.000474756, -2.94259e-05, 1.92302e-06),
}  # fmt: skip


def rows(d2, d6, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (17.307, 2.1, 1.497),  # 1
        (707.741, d2, None),
        (-30.387, 1.0, 1.8061),
        (5.676, 3.33, None),
        (13.512, 1.5, 1.92286),  # 5
        (32.467, d6, None),
        (0.0, 0.0, None),
        (5.515, 2.6, 1.497),
        (-104.444, 0.1, None),
        (6.348, 0.5, 2.00069),  # 10
        (4.03, 2.73, 1.56384),
        (13.42, d12, None),
        (-4.071, 1.0, 1.48749),
        (-19.326, d14, None),
        (0.0, 0.86, 1.53996),  # 15
        (0.0, 0.27, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 18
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
