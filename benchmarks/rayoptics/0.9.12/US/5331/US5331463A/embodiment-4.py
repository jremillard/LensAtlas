"""Zoom lens, 16 elements, 29.01 to 105.43 mm, f/4 to 7.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d26, d31
    1: (1.75, 1.5, 17.439, 9.28337),
    2: (1.75, 15.621, 8.661, 32.67694),
    3: (1.75, 21.576, 2.636, 81.81546),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    29: (0.0, 2.0587e-05, 8.6201e-08, -4.8242e-10, 2.7293e-12),
}  # fmt: skip


def rows(d4, d10, d26, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (123.2807, 1.2, 1.6968),  # 1
        (28.1453, 7.056, None),
        (31.7325, 5.4876, 1.53172),
        (302.3165, d4, None),
        (-125.1445, 1.0, 1.834),  # 5
        (33.3387, 0.6923, None),
        (40.674, 3.6156, 1.65844),
        (-1157.9848, 0.15, None),
        (32.3632, 5.6348, 1.51823),
        (-60.9035, d10, None),  # 10
        (-87.8043, 1.0, 1.7859),
        (16.2024, 0.9097, None),
        (31.3832, 2.9131, 1.7847),
        (-49.7711, 3.5341, None),
        (-18.0019, 1.2081, 1.6583),  # 15
        (-22.3951, 4.7231, None),
        (0.0, 3.4676, None),
        (-115.0, 2.13, 1.68893),
        (-64.56, 0.5, None),
        (484.4333, 3.3939, 1.54739),  # 20
        (-26.1713, 0.5903, None),
        (146.1389, 0.435, 1.78472),
        (17.3114, 5.4869, 1.58313),
        (-25.9767, 1.25, None),
        (-19.9068, 1.483, 1.741),  # 25
        (-20.9013, d26, None),
        (-38.0869, 2.7902, 1.84666),
        (-21.4684, 2.6534, None),
        (-16.2903, 0.3593, 1.52492),
        (-17.4211, 1.35, 1.7725),  # 30
        (82.1742, d31, None),  # 31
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
