"""Zoom lens, 9 elements, 1 to 9.5 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d17, d19
    1: (0.15, 3.87, 1.19, 1.3, 0.2918161),
    2: (2.41, 1.61, 0.62, 1.87, 0.292586),
    3: (3.74, 0.28, 1.19, 1.3, 0.2917911),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.76614, -0.017306, -0.00041836, -0.0014341, -9.4548e-05),
    17: (-2.3941, -0.00073507, -0.0041854, -0.00017938, -0.0011969),
}  # fmt: skip


def rows(d5, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (9.039, 0.32, 1.80518),  # 1
        (4.6091, 1.46, 1.60311),
        (-863.9961, 0.04, None),
        (4.084, 0.78, 1.6935),
        (10.4993, d5, None),  # 5
        (5.8369, 0.1, 1.883),
        (1.3353, 0.6546, None),
        (-2.4875, 0.1, 1.6968),
        (2.1798, 0.22, None),
        (2.8608, 0.36, 1.84666),  # 10
        (-29.2014, d11, None),
        (0.0, 0.22, None),
        (2.9331, 0.52, 1.58313),
        (-8.3634, d14, None),
        (3.1747, 0.1, 1.84666),  # 15
        (1.3735, 0.84, 1.58313),
        (-3.3396, d17, None),
        (0.0, 1.06, 1.51633),
        (0.0, d19, None),  # 19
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
