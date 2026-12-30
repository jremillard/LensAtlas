"""Zoom lens, 8 elements, 7.73 to 19.64 mm, f/2.77 to 4.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.39  # no value depends on it

POSITIONS = {  # d4, d8, d9, d15, d22
    1: (0.763, 6.277, 4.273, 0.611, 0.999746),
    2: (3.973, 3.067, 2.848, 2.035, 1.000511),
    3: (6.24, 0.8, 0.8, 4.084, 1.000004),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -0.00085931, -2.5833e-05, -5.5901e-07),
    14: (0.0, -0.00055807, -5.2489e-05, 5.6295e-06),
}  # fmt: skip


def rows(d4, d8, d9, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (17.5049, 0.8978, 1.84666),  # 1
        (10.5005, 0.7694, None),
        (19.8228, 2.3338, 1.6968),
        (-21.2277, d4, None),
        (-12.5918, 0.6118, 1.6968),  # 5
        (5.9734, 0.0302, None),
        (5.5266, 1.4697, 1.84666),
        (9.6937, d8, None),
        (0.0, d9, None),
        (5.1682, 2.9793, 1.6935),  # 10
        (-17.4785, 0.902, None),
        (24.9893, 0.9308, 1.84666),
        (3.9371, 1.2093, None),
        (5.9508, 1.7629, 1.6935),
        (17.6297, d15, None),  # 15
        (11.009, 1.5, 1.69895),
        (15.5765, 0.5, None),
        (0.0, 1.2, 1.51633),
        (0.0, 3.3, 1.54771),
        (0.0, 0.375, None),  # 20
        (0.0, 0.45, 1.51633),
        (0.0, d22, None),  # 22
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
