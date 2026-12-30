"""Zoom lens, 9 elements, 1 to 7.27 mm, f/2.05 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d12, d16, d20
    1: (0.12, 2.21, 0.85, 0.43, 0.2012429),
    2: (1.35, 0.98, 0.42, 0.86, 0.2026866),
    3: (2.08, 0.26, 0.74, 0.55, 0.1803507),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.07806, 0.002349, -0.0004347, 0.0, 0.0),
    4: (9.802, 0.0105, -0.002064, 0.0, 0.0),
    11: (-0.8659, -0.01354, 0.005787, -0.005427, 0.002752),
    16: (-1.202, 0.02997, 0.0585, -0.1051, -0.3643),
    18: (18.18, -0.01978, 0.3777, -1.178, 1.173),
}  # fmt: skip


def rows(d4, d9, d12, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (2.513, 0.118, 1.84666),  # 1
        (1.788, 0.086, None),
        (1.857, 1.036, 1.60311),
        (-8.055, d4, None),
        (-24.157, 0.107, 1.883),  # 5
        (0.866, 0.373, None),
        (-1.592, 0.107, 1.51742),
        (1.145, 0.291, 1.84666),
        (9.961, d9, None),
        (0.0, 0.19, None),  # 10
        (1.378, 0.496, 1.58913),
        (-44.217, d12, None),
        (1.815, 0.107, 1.84666),
        (0.898, 0.011, None),
        (0.934, 0.561, 1.58913),  # 15
        (-3.224, d16, None),
        (-2.063, 0.107, 1.8061),
        (-4.905, 0.496, None),
        (0.0, 0.863, 1.51633),
        (0.0, d20, None),  # 20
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
