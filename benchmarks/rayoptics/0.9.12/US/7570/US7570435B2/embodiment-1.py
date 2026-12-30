"""Zoom lens, 7 elements, 5.36 to 16.71 mm, f/2.98 to 5.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (14.79, 2.7, 6.1),
    2: (8.07, 9.09, 4.47),
    3: (2.37, 19.06, 2.64),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.3612, 7.17e-06, -3.185e-06, -1.903e-09, -1.34e-09, 0.0),
    4: (0.0, -9.258e-05, 1.154e-06, 0.0, 0.0, 0.0),
    6: (0.0, -0.0005397, -1.839e-05, 1.169e-07, -3.148e-08, 0.0),
    13: (0.0, 0.0004422, -5.274e-05, 6.216e-06, -3.426e-07, 7.09e-09),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (51.824, 1.1, 1.805),  # 1
        (6.287, 2.433, None),
        (12.887, 1.4, 2.4),
        (17.651, d4, None),
        (0.0, 0.3, None),  # 5
        (4.617, 1.9, 1.805),
        (30.191, 0.5, 1.717),
        (4.069, 0.6, None),
        (19.289, 0.6, 1.62),
        (4.413, 1.2, 1.589),  # 10
        (-12.764, d11, None),
        (-237.873, 1.1, 1.665),
        (-15.297, d13, None),
        (0.0, 0.9, 1.517),
        (0.0, 0.87, None),  # 15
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
