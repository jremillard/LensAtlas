"""Zoom lens, 10 elements, 4.9 to 45.1 mm, f/1.48 to 2.71. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d19
    1: (0.7, 13.383, 6.099, 1.0, 1.735448),
    2: (9.807, 4.276, 1.468, 5.631, 1.721387),
    3: (12.45, 1.633, 4.958, 2.141, 1.731518),
}

ASPHERES = {  # surface: K, A4, A6
    8: (-1.59927, -0.000738884, -2.01243e-05),
    11: (-0.664273, -0.000213723, -1.52307e-07),
    12: (-5.49224, 2.18903e-05, -1.59533e-08),
    16: (0.28355, -0.000189844, -1.24516e-05),
}  # fmt: skip


def rows(d5, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (48.297, 0.9, 1.80518),  # 1
        (17.773, 4.53, 1.60311),
        (-67.81, 0.2, None),
        (14.614, 2.67, 1.6968),
        (42.51, d5, None),  # 5
        (42.51, 0.6, 1.7725),
        (4.872, 2.15, None),
        (-6.344, 0.8, 1.66547),
        (6.163, 1.8, 1.80518),
        (-187.168, d10, None),  # 10
        (7.284, 4.6, 1.66547),
        (-10.816, 0.1, None),
        (26.909, 2.4, 1.51633),
        (-60.749, 0.6, 1.84666),
        (6.45, d15, None),  # 15
        (7.829, 2.85, 1.5145),
        (-28.035, d17, None),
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
