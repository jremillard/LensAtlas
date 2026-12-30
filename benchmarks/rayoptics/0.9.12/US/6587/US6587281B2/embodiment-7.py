"""Zoom lens, 10 elements, 5.906 to 60.14 mm, f/2.8 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d10, d11, d15, d19
    1: (0.9, 23.06, 5.47, 4.46, 7.83),
    2: (12.88, 11.04, 2.54, 5.82, 9.4),
    3: (21.71, 2.3, 0.68, 14.69, 2.41),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (0.454, -0.000306324, -2.61787e-06, -1.65182e-07),
    13: (18.609, 0.000384567, -2.87601e-08, 1.93141e-07),
    18: (1.557, 0.000101895, 0.0, 0.0),
    19: (1.097, 0.000300733, 7.17409e-06, -1.31885e-07),
}  # fmt: skip


def rows(d5, d10, d11, d15, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (44.689, 1.42, 1.84666),  # 1
        (25.256, 5.47, 1.6516),
        (249.304, 0.09, None),
        (29.23, 3.19, 1.6968),
        (91.595, d5, None),  # 5
        (51.908, 0.95, 1.816),
        (7.663, 5.02, None),
        (-23.041, 0.73, 1.51742),
        (10.929, 2.74, 1.84666),
        (53.992, d10, None),  # 10
        (0.0, d11, None),
        (8.014, 3.17, 1.6935),
        (-23.3, 0.1, None),
        (16.827, 0.77, 1.84666),
        (6.933, d15, None),  # 15
        (-7.127, 0.9, 1.80518),
        (-14.05, 0.1, None),
        (30.417, 2.76, 1.6935),
        (-10.866, d19, None),
        (0.0, 3.5, 1.51633),  # 20
        (0.0, 1.0, None),  # 21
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
