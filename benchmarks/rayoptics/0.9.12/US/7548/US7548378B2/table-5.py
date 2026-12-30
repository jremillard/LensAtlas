"""Zoom projection lens, 15 elements, 15.87 to 30.69 mm, f/2.28 to 3.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.79  # no value depends on it

POSITIONS = {  # d2, d11, d15, d26, d30
    1: (1.4, 4.34, 25.77, 34.0, 0.5136955),
    2: (6.69, 3.72, 11.8, 43.29, 0.5211334),
    3: (4.16, 3.22, 0.79, 57.34, 0.4980096),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.297972, 4.04979e-05, -1.59888e-07, 2.13152e-09, -1.46011e-11, 4.55353e-14),
    20: (-0.46007, -3.33871e-05, -3.39799e-09, 9.18212e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d11, d15, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (116.697, 2.2, 1.5168),  # 1
        (0.0, d2, None),
        (85.134, 2.0, 1.8061),
        (14.034, 5.97, None),
        (-24.421, 1.5, 1.834),  # 5
        (48.294, 5.19, 1.6727),
        (-16.154, 0.61, None),
        (-14.156, 1.5, 1.801),
        (-42.422, 0.2, None),
        (411.694, 2.74, 1.80518),  # 10
        (-36.238, d11, None),
        (-17.292, 1.4, 1.7847),
        (-26.442, 0.2, None),
        (-218.931, 1.96, 1.76182),
        (-54.642, d15, None),  # 15
        (25.004, 5.21, 1.497),
        (-130.032, 0.2, None),
        (42.548, 2.76, 1.48749),
        (299.97, 8.18, None),
        (-59.829, 2.0, 1.7433),  # 20
        (139.104, 4.17, None),
        (-155.897, 1.4, 1.8061),
        (26.213, 5.37, 1.48749),
        (-33.016, 0.2, None),
        (-224.654, 4.31, 1.497),  # 25
        (-23.497, d26, None),
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.66, None),
        (0.0, 3.0, 1.48745),
        (0.0, d30, None),  # 30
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
