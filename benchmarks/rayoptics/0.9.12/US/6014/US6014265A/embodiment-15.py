"""Zoom lens, 6 elements, 39.14 to 116.4 mm, f/4.64 to 10.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13
    1: (0.6, 3.234, 16.16, 9.668),
    2: (3.43, 7.523, 8.118, 31.629),
    3: (8.885, 10.641, 2.8, 68.273),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.556, 7.1407e-05, 4.1778e-07, 3.9989e-09, 4.8052e-11),
    12: (-1.1777, 1.7761e-05, 2.7425e-07, -3.7741e-09, 1.1455e-11),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-43.8601, 1.8, 1.78472),  # 1
        (-1030.7853, 0.15, None),
        (24.1803, 2.5, 1.51823),
        (139.6404, d4, None),
        (29.5852, 2.3, 1.6727),  # 5
        (206.6298, 0.7, None),
        (0.0, d7, None),
        (-15.7528, 1.6, 1.78472),
        (-23.7259, 3.4834, None),
        (221.9716, 4.0, 1.52542),  # 10
        (-16.3581, d11, None),
        (-15.0483, 1.9, 1.52542),
        (96.7496, d13, None),  # 13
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
