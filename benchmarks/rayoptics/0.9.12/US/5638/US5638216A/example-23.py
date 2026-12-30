"""Zoom lens, 10 elements, 1 to 9.9 mm, f/1.6 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d19, d21
    1: (0.16, 3.5, 1.28, 1.59, 0.2005456),
    2: (2.21, 1.45, 0.54, 2.33, 0.2016859),
    3: (3.42, 0.25, 1.28, 1.59, 0.1846197),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (2.5389, -0.030087, -0.00076167, -0.0030263, 1.9403e-05),
}  # fmt: skip


def rows(d5, d11, d14, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (9.0539, 0.2301, 1.80518),  # 1
        (4.2474, 0.9558, 1.60311),
        (-23.009, 0.0354, None),
        (3.2644, 0.4602, 1.6935),
        (6.2931, d5, None),  # 5
        (4.2876, 0.1239, 1.883),
        (1.1941, 0.5301, None),
        (-1.9465, 0.1239, 1.6968),
        (1.9767, 0.1947, None),
        (2.6439, 0.3009, 1.84666),  # 10
        (-25.115, d11, None),
        (0.0, 0.1947, None),
        (2.9181, 0.5664, 1.58313),
        (-6.6244, d14, None),
        (3.6972, 0.1062, 1.84666),  # 15
        (1.5624, 0.6903, 1.51633),
        (-4.7589, 0.0265, None),
        (-1096.8046, 0.2124, 1.60311),
        (-5.4821, d19, None),
        (0.0, 0.885, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
