"""Zoom lens, 16 elements, 7.31 to 86.4 mm, f/2.7 to 5.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.37  # no value depends on it

POSITIONS = {  # d5, d13, d20, d25, d32
    1: (2.8, 26.5465, 12.3712, 5.0, 0.989555),
    2: (30.0853, 9.4764, 1.5905, 24.4219, 0.996238),
    3: (48.9465, 2.5, 0.5, 44.7056, 1.004398),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (1.3115, 2.8377e-05, -8.3876e-08, 2.1857e-09, -1.9709e-11),
}  # fmt: skip


def rows(d5, d13, d20, d25, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (82.856, 1.7, 1.84666),  # 1
        (53.7263, 7.38, 1.6516),
        (301.4766, 0.1, None),
        (55.7153, 5.8, 1.49782),
        (219.4287, d5, None),  # 5
        (54.9985, 1.2, 1.83481),
        (10.6469, 5.5, None),
        (-33.4982, 1.2, 1.7725),
        (23.961, 0.5, None),
        (18.6438, 4.4, 1.84666),  # 10
        (-27.6262, 0.49, None),
        (-20.2678, 0.8, 1.8044),
        (142.9604, d13, None),
        (0.0, 0.8, None),
        (28.7946, 1.96, 1.8061),  # 15
        (16.3971, 3.2, 1.49782),
        (-39.8655, 1.0, None),
        (22.7205, 3.2, 1.48749),
        (-15.2325, 1.05, 1.56384),
        (50.0, d20, None),  # 20
        (27.1863, 4.2, 1.58913),
        (-38.3195, 0.1, None),
        (16.2745, 2.74, 1.6393),
        (49.991, 1.13, 1.79504),
        (11.8165, d25, None),  # 25
        (21.1657, 3.5, 1.755),
        (-250.0, 2.2, 1.80518),
        (58.3737, 5.0447, None),
        (0.0, 1.72, 1.54437),
        (0.0, 0.96, None),  # 30
        (0.0, 0.5, 1.5168),
        (0.0, d32, None),  # 32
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
