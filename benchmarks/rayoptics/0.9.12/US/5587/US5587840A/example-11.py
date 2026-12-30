"""Zoom lens, 8 elements, 29.09 to 109.59 mm, f/5.75 to 9.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d7, d13, d16
    1: (0.5, 3.51, 2.91, 12.0, 5.457592),
    2: (3.31, 4.64, 6.55, 8.37, 14.065234),
    3: (14.28, 9.34, 12.39, 2.53, 48.45357),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.01199, 1.90059e-05, 8.20044e-07, -7.36515e-09, -7.16646e-13),
    14: (-1.08274, 6.67839e-05, 7.53885e-07, -8.83717e-09, 2.60189e-11),
}  # fmt: skip


def rows(d4, d6, d7, d13, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (107.683, 3.31, 1.48749),  # 1
        (-37.723, 0.1, None),
        (-36.465, 1.25, 1.846659),
        (-199.544, d4, None),
        (16.566, 2.56, 1.740769),  # 5
        (25.961, d6, None),
        (0.0, d7, None),
        (-10.615, 1.13, 1.882997),
        (-17.252, 0.19, None),
        (51.259, 3.26, 1.48749),  # 10
        (-23.833, 0.13, None),
        (-369.812, 4.01, 1.583126),
        (-14.375, d13, None),
        (-10.361, 0.13, 1.52421),
        (-14.923, 1.88, 1.804),  # 15
        (-164.429, d16, None),  # 16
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
