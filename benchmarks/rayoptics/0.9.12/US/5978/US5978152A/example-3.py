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
    1: (0.7, 13.383, 6.099, 1.014, 1.588542),
    2: (9.806, 4.277, 1.666, 5.497, 1.610508),
    3: (12.45, 1.633, 5.05, 2.063, 1.634374),
}

ASPHERES = {  # surface: K, A4, A6
    8: (-0.786417, -0.00038492, -2.72545e-05),
    11: (-1.0329, -3.58814e-05, 7.1911e-07),
    12: (-0.436782, 9.82512e-05, 1.50306e-07),
    16: (0.168183, -0.000387598, -6.13115e-06),
}  # fmt: skip


def rows(d5, d10, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (48.011, 0.9, 1.80518),  # 1
        (17.638, 4.53, 1.60311),
        (-68.747, 0.2, None),
        (14.582, 2.67, 1.6968),
        (42.499, d5, None),  # 5
        (42.499, 0.6, 1.7725),
        (4.807, 2.15, None),
        (-6.623, 0.8, 1.66547),
        (5.464, 1.8, 1.80518),
        (0.0, d10, None),  # 10
        (10.798, 3.7, 1.66547),
        (-17.447, 0.11, None),
        (6.048, 3.0, 1.51633),
        (246.866, 0.6, 1.84666),
        (5.113, d15, None),  # 15
        (7.34, 2.87, 1.5145),
        (-35.699, d17, None),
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
