"""Zoom lens, 17 elements, 36.2 to 131 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d17, d23, d29, d31
    1: (39.258, 4.907, 10.682, 0.65, 38.083518),
    2: (17.095, 7.939, 6.011, 24.457, 38.08505),
    3: (0.65, 23.965, 0.5, 30.395, 38.072455),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.0108e-07, -1.726e-09, 2.2527e-12, -1.9554e-15),
    10: (0.0, 8.0578e-07, 3.8063e-09, -1.2553e-11, 2.6607e-14),
    17: (0.0, 1.8796e-06, 1.6898e-09, -3.0787e-11, 9.7607e-14),
}  # fmt: skip


def rows(d9, d17, d23, d29, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (-223.0764, 1.85, 1.76182),  # 1
        (-93.5144, 0.12, None),
        (-116.7127, 0.85, 1.81554),
        (28.7056, 0.12, None),
        (27.6554, 4.85, 1.84666),  # 5
        (75.2765, 0.834, None),
        (94.268, 2.0, 1.48749),
        (-325.4895, 0.8, 1.6968),
        (37.8726, d9, None),
        (38.7791, 1.0, 1.85026),  # 10
        (19.8769, 6.2, 1.6968),
        (-74.0633, 0.55, 1.84666),
        (-358.8865, 0.12, None),
        (37.0599, 3.5, 1.497),
        (-226.1367, 0.12, None),  # 15
        (35.5491, 3.0, 1.497),
        (153.643, d17, None),
        (0.0, 2.0, None),
        (341.9337, 1.91, 1.53358),
        (20.0111, 3.7582, None),  # 20
        (-20.8036, 0.65, 1.51821),
        (21.9088, 2.15, 1.72825),
        (-298.0561, d23, None),
        (-167.0599, 2.5, 1.53113),
        (-35.3445, 0.1, None),  # 25
        (-435.8022, 5.85, 1.48749),
        (-14.4781, 0.12, None),
        (-14.4036, 0.85, 1.834),
        (-28.0912, d29, None),
        (-250.4406, 2.2, 1.57135),  # 30
        (-132.5105, d31, None),  # 31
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
