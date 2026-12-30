"""Zoom lens, 9 elements, 6.61 to 31.74 mm, f/3.37 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d7, d11, d14, d16
    1: (0.57, 10.77, 0.48, 3.35, 4.24),
    2: (5.62, 5.68, 1.92, 7.18, 3.64),
    3: (9.27, 0.43, 0.15, 12.47, 2.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -1.80006e-05, -1.32046e-07, 0.0, 0.0),
    2: (0.0, 1.72341e-05, -4.0426e-08, 0.0, 0.0),
    3: (0.0, 0.000330809, -6.93335e-06, 1.83679e-07, -2.54736e-09),
    4: (-1.404, 0.000512084, 2.34364e-06, 2.19326e-07, 1.22205e-09),
    9: (-3.142, 0.00144837, -1.26704e-05, 5.36646e-07, -1.42543e-07),
    11: (0.0, 0.00160777, 4.12926e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d7, d11, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (14.006, 3.21, 1.497),  # 1
        (-63.961, d2, None),
        (-62.128, 0.8, 1.8061),
        (8.732, 2.19, None),
        (-9.634, 0.71, 1.6968),  # 5
        (27.04, 1.51, 1.92286),
        (-27.632, d7, None),
        (0.0, 0.37, None),
        (7.059, 2.61, 1.77377),
        (-5.168, 0.6, 1.68893),  # 10
        (13.827, d11, None),
        (5.051, 1.62, 1.816),
        (12.402, 0.5, 2.00069),
        (4.165, d14, None),
        (38.36, 2.35, 2.00069),  # 15
        (-17.347, d16, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.6, None),  # 20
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
