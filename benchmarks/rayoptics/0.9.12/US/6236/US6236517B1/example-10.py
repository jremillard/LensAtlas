"""Zoom lens, 9 elements, 39.67 to 101.24 mm, f/4 to 7.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d16
    1: (0.9, 15.7, 3.713107),
    2: (12.13, 7.21, 21.93013),
    3: (21.64, 1.19, 46.26756),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.03015, 8.045e-06, -1.134e-07, 1.843e-09, -1.305e-11),
}  # fmt: skip


def rows(d4, d11, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (48.86, 1.2, 1.84665),  # 1
        (35.26, 0.3, None),
        (24.35, 2.8, 1.48749),
        (166.6, d4, None),
        (0.0, 2.0, None),  # 5
        (-17.23, 1.2, 1.48749),
        (-168.98, 8.49, 1.80517),
        (-33.56, 4.74, None),
        (36.0, 1.1, 1.84665),
        (17.05, 5.3, 1.58312),  # 10
        (-30.35, d11, None),
        (-49.04, 3.4, 1.69894),
        (-25.21, 1.1, 1.58913),
        (85.79, 8.0, None),
        (-65.34, 1.5, 1.63853),  # 15
        (169.94, d16, None),  # 16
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
