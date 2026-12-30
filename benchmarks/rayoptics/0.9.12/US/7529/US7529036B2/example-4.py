"""Zoom projection lens, 11 elements, 16.74 to 26.7 mm, f/2.21 to 2.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.84  # no value depends on it

POSITIONS = {  # d9, d13, d21, d23
    1: (21.88, 0.5, 33.5, -0.4622671),
    2: (11.69, 2.17, 38.54, -0.5583417),
    3: (3.67, 4.61, 44.48, -0.7077995),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    14: (-215.9165614, 0.0016287301, -0.0013393965, 0.00041783341, -5.6796213e-05, 1.7385895e-06, 3.7114769e-07, -2.6615855e-08, -1.3336433e-09, 1.2436743e-10),
    15: (-484.9157409, 0.0016032325, -0.0015713781, 0.00048880234, -5.7149848e-05, 6.5518823e-09, 4.2170928e-07, 1.8090702e-08, -7.2873053e-09, 3.5511789e-10),
}  # fmt: skip


def rows(d9, d13, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (85.678, 4.8, 1.51633),  # 1
        (1834.292, 0.5, None),
        (44.849, 2.0, 1.6516),
        (20.351, 5.01, None),
        (83.172, 1.4, 1.744),  # 5
        (22.503, 3.46, None),
        (110.743, 3.0, 1.78472),
        (-115.394, 1.3, 1.58913),
        (34.851, d9, None),
        (80.877, 2.85, 1.83481),  # 10
        (-101.83, 26.1, None),
        (39.338, 4.07, 1.58913),
        (-31.928, d13, None),
        (-46.651, 1.5, 1.68893),
        (-49.128, 1.79, None),  # 15
        (-20.908, 1.2, 1.78472),
        (82.725, 1.07, None),
        (133.987, 3.64, 1.51633),
        (-33.571, 0.54, None),
        (-56.039, 3.73, 1.62004),  # 20
        (-19.282, d21, None),
        (0.0, 3.0, None),
        (0.0, d23, None),  # 23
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
