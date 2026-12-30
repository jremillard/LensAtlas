"""Zoom projection lens, 15 elements, 15.87 to 30.67 mm, f/2.29 to 3.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.79  # no value depends on it

POSITIONS = {  # d2, d10, d14, d25, d29
    1: (1.41, 4.82, 26.0, 34.0, 0.496001),
    2: (6.76, 4.18, 11.71, 43.57, 0.4964869),
    3: (4.21, 3.55, 0.79, 57.68, 0.4860534),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.3026536, 4.46478e-05, -1.45766e-07, 1.72279e-09, -1.05638e-11, 3.28893e-14),
    20: (0.0, 2.57826e-05, -4.19184e-09, -2.80074e-11, 9.94301e-14, 0.0),
}  # fmt: skip


def rows(d2, d10, d14, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (112.115, 2.2, 1.5168),  # 1
        (0.0, d2, None),
        (112.458, 2.0, 1.7433),
        (14.579, 5.91, None),
        (-23.369, 1.5, 1.834),  # 5
        (59.812, 6.16, 1.53172),
        (-12.5, 1.5, 1.8042),
        (-29.515, 0.2, None),
        (-809.806, 2.62, 1.80518),
        (-36.139, d10, None),  # 10
        (-15.687, 1.4, 1.8042),
        (-22.903, 0.2, None),
        (1422.517, 1.98, 1.7495),
        (-75.841, d14, None),
        (311.435, 2.62, 1.497),  # 15
        (-91.626, 0.2, None),
        (22.113, 6.0, 1.48749),
        (-152.717, 8.52, None),
        (-46.003, 2.0, 1.694),
        (-78.165, 2.95, None),  # 20
        (-77.844, 3.2, 1.8061),
        (21.782, 7.8, 1.497),
        (-30.117, 0.2, None),
        (-88.769, 3.5, 1.62299),
        (-31.122, d25, None),  # 25
        (-100.0, 3.0, 1.7725),
        (-44.0, 0.66, None),
        (0.0, 3.0, 1.48745),
        (0.0, d29, None),  # 29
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
