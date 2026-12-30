"""Zoom lens, 15 elements, 18.54 to 34.09 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.93  # no value depends on it

POSITIONS = {  # d7, d12, d18, d26
    1: (17.17, 0.97, 8.09, 38.486279),
    2: (4.95, 5.65, 3.41, 48.061066),
    3: (1.03, 8.15, 0.91, 54.594232),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 7.065e-06, -4.514e-10, -1.415e-12, 6.497e-15),
    26: (0.0, 9.732e-06, 1.503e-08, 1.014e-11, 1.813e-13),
}  # fmt: skip


def rows(d7, d12, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (66.61, 2.2, 1.7725),  # 1
        (19.5, 14.21, None),
        (-49.03, 2.2, 1.7859),
        (-51.7, 5.27, None),
        (-42.65, 1.2, 1.83481),  # 5
        (-10141.3, 2.26, 1.84666),
        (-78.23, d7, None),
        (113.2, 1.1, 1.84666),
        (30.25, 4.6, 1.48749),
        (-59.58, 0.15, None),  # 10
        (34.66, 4.35, 1.62004),
        (-77.21, d12, None),
        (0.0, 3.08, None),
        (-46.81, 1.29, 1.883),
        (373.45, 1.63, None),  # 15
        (-46.63, 1.28, 1.713),
        (29.87, 4.35, 1.84666),
        (-111.1, d18, None),
        (30.51, 6.68, 1.6968),
        (-35.74, 1.0, 1.76182),  # 20
        (-116.4, 0.2, None),
        (31.43, 1.31, 1.80518),
        (21.79, 2.97, None),
        (81.54, 8.84, 1.60311),
        (-19.64, 1.6, 1.80518),  # 25
        (-54.29, d26, None),  # 26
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
