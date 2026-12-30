"""Zoom lens, 6 elements, 6.47 to 18.45 mm, f/2.5 to 4.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d10, d12, d16
    1: (16.24, 8.49, 1.04, 0.495462),
    2: (6.7, 11.75, 1.61, 0.511879),
    3: (1.66, 13.03, 7.0, 0.513577),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 0.000249405, -2.2654e-05, 1.20574e-06, -3.0417e-08, 2.88131e-10),
    2: (0.0, -0.000307168, -2.26485e-05, -5.65463e-07, 6.2815e-08, -2.46064e-09),
    5: (0.0, -0.000426336, -2.05869e-06, -1.54057e-07, 0.0, 0.0),
    6: (0.0, 0.000814466, -6.04587e-06, 8.46598e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (75.147, 0.72, 1.85049),  # 1
        (5.434, 2.92, None),
        (11.603, 1.41, 1.92286),
        (25.413, d4, None),
        (5.668, 2.44, 1.63246),  # 5
        (-13.663, 1.32, None),
        (-23.369, 0.52, 2.0816),
        (6.542, 1.11, None),
        (13.88, 1.67, 1.51742),
        (-6.132, d10, None),  # 10
        (-6.976, 1.2, 1.75211),
        (-8.992, d12, None),
        (0.0, 0.64, 1.54892),
        (0.0, 0.64, None),
        (0.0, 0.64, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
