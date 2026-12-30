"""Zoom lens, 9 elements, 9.271 to 26.189 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d10, d25
    1: (0.6, 0.8, 11.979, 0.2502827),
    2: (6.49, 1.33, 5.559, 0.2497918),
    3: (11.247, 0.8, 1.332, 0.2500809),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 2.0329e-06, 2.4324e-07, -1.7558e-09, 6.9383e-12),
}  # fmt: skip


def rows(d4, d8, d10, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (35.6256, 1.8, 1.84666),  # 1
        (22.2778, 0.6, None),
        (17.1279, 5.6, 1.6968),
        (-112.6184, d4, None),
        (25.0568, 0.9, 1.6968),  # 5
        (7.1988, 2.6, None),
        (-14.8105, 0.9, 1.6968),
        (13.509, d8, None),
        (16.9942, 2.0, 1.84666),
        (-84.8888, d10, None),  # 10
        (0.0, 1.5, None),
        (12.4241, 4.0083, 1.7495),
        (-16.3307, 0.15, None),
        (-12.795, 1.0, 1.84666),
        (13.1953, 1.439, None),  # 15
        (37.593, 3.0, 1.6968),
        (-14.0396, 0.15, None),
        (33.3805, 2.2, 1.6968),
        (-48.7903, 5.4, None),
        (0.0, 8.6, 1.51633),  # 20
        (0.0, 1.0, 1.51633),
        (0.0, 4.0, 1.54771),
        (0.0, 0.8, None),
        (0.0, 1.7, 1.51633),
        (0.0, d25, None),  # 25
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
