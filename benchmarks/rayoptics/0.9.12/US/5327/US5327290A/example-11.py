"""Zoom lens, 3 elements, 39.3 to 77.5 mm, f/4 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6
    1: (22.768, 11.73171),
    2: (16.425, 28.96665),
    3: (11.908, 53.1567),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.5018, -3.2667e-05, -1.9314e-07, -2.6162e-08, 7.5722e-10, -1.3941e-11),
    2: (-1.94829, 2.8608e-05, 1.8842e-07, -2.4996e-09, 4.938e-11, -6.727e-12),
    4: (0.002, 4.109e-05, 3.7818e-08, 5.8283e-10, 3.6793e-11, -3.458e-13),
    5: (1.7377, 4.8509e-05, -2.3791e-07, 2.1497e-09, -4.2474e-11, 1.7971e-13),
    6: (-3.1359, 2.9356e-05, 2.9483e-08, -2.543e-09, 7.9055e-12, 4.0582e-15),
}  # fmt: skip


def rows(d4, d6):
    """Surfaces 1 to 6: radius (0 is flat), thickness, index."""
    return [
        (-36.716, 1.222, 1.8335),  # 1
        (-64.476, 7.065, None),
        (-188.456, 4.548, 1.5168),
        (-12.087, d4, None),
        (-50.454, 1.0, 1.7725),  # 5
        (45.05, d6, None),  # 6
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
