"""Zoom lens, 10 elements, 4.825 to 44.488 mm, f/1.46 to 2.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d19
    1: (0.7, 13.383, 6.099, 1.014, 1.593629),
    2: (9.806, 4.277, 1.666, 5.497, 1.574914),
    3: (12.45, 1.633, 5.05, 2.063, 1.637039),
}

ASPHERES = {  # surface: K, A4, A6
    8: (-1.30349, -0.000601825, -2.10812e-05),
    11: (-0.79991, -0.000139502, 2.02487e-07),
    12: (-6.26902, -4.75872e-06, 1.65237e-07),
    16: (-0.0199544, -0.000207422, -6.99987e-06),
}  # fmt: skip


def rows(d5, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (48.28, 0.9, 1.80518),  # 1
        (17.748, 4.53, 1.60311),
        (-67.68, 0.2, None),
        (14.615, 2.67, 1.6968),
        (42.483, d5, None),  # 5
        (42.483, 0.6, 1.7725),
        (4.842, 2.15, None),
        (-6.474, 0.8, 1.66547),
        (5.874, 1.8, 1.80518),
        (-323.142, d10, None),  # 10
        (7.889, 4.55, 1.66547),
        (-14.939, 0.1, None),
        (9.748, 2.4, 1.51633),
        (-104.18, 0.6, 1.84666),
        (5.767, d15, None),  # 15
        (7.481, 2.87, 1.5145),
        (-31.976, d17, None),
        (0.0, 4.3, 1.51633),
        (0.0, d19, None),  # 19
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
out["fw_f1"] = None  # this program cannot calculate it
out["fw_f2"] = None  # this program cannot calculate it
out["fw_f3"] = None  # this program cannot calculate it
out["fw_f4"] = None  # this program cannot calculate it
print(json.dumps(out))
