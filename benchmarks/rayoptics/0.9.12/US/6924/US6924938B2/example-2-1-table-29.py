"""Zoom lens of a digital camera, 12 elements, 5.8 to 17.3 mm, f/2.71 to 3.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d10, d11, d19, d23
    1: (1.2, 14.95, 7.24, 2.0, 0.995536),
    2: (11.32, 4.83, 3.95, 5.3, 0.987593),
    3: (15.14, 1.01, 1.0, 8.25, 0.977547),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.000112052, -8.10477e-07, 4.6247e-09, -1.54132e-11),
    12: (0.0, -7.35995e-05, 7.34774e-08, -6.37395e-09, -1.28077e-12),
    20: (0.0, -6.86256e-05, 2.33037e-06, -9.0205e-08, 1.62904e-09),
}  # fmt: skip


def rows(d5, d10, d11, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (120.0, 1.4, 1.84666),  # 1
        (47.947, 4.0, 1.7725),
        (777.8, 0.1, None),
        (34.0, 3.13, 1.62299),
        (174.44, d5, None),  # 5
        (-86.538, 1.0, 1.697),
        (7.654, 5.0, None),
        (-12.1, 3.5, 1.51742),
        (19.645, 3.22, 1.7495),
        (-23.799, d10, None),  # 10
        (0.0, d11, None),
        (11.864, 3.1, 1.744),
        (-214.33, 1.25, None),
        (16.47, 0.8, 1.7552),
        (7.8, 4.5, 1.5168),  # 15
        (-124.0, 0.8, 1.7552),
        (8.71, 0.61, None),
        (17.585, 2.25, 1.62041),
        (-34.112, d19, None),
        (10.92, 2.53, 1.48749),  # 20
        (100.0, 3.16, None),
        (0.0, 3.26, 1.5168),
        (0.0, d23, None),  # 23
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
