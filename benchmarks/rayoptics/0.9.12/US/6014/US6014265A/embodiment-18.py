"""Zoom lens, 6 elements, 39.15 to 116.43 mm, f/4.64 to 10.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d11, d13
    1: (2.0, 3.043, 14.952, 9.737),
    2: (5.221, 6.685, 7.063, 31.744),
    3: (9.837, 9.003, 2.0, 68.918),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.5464, 7.1858e-05, 2.5263e-07, -5.2903e-11, 1.2826e-11),
    12: (-1.1783, 1.788e-05, 1.4896e-07, 1.512e-09, 3.5627e-12),
}  # fmt: skip


def rows(d4, d7, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-44.376, 1.8, 1.78472),  # 1
        (-1897.3346, 0.15, None),
        (22.6448, 2.3, 1.51823),
        (128.221, d4, None),
        (25.7558, 2.1, 1.6727),  # 5
        (109.3944, 1.5, None),
        (0.0, d7, None),
        (-15.5145, 1.6, 1.78472),
        (-23.2694, 3.2938, None),
        (156.633, 3.8, 1.52542),  # 10
        (-17.051, d11, None),
        (-14.7576, 1.9, 1.52542),
        (98.3688, d13, None),  # 13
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
