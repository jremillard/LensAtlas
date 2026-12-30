"""Zoom lens, 9 elements, 6.28 to 16.60 mm, f/2.9 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.31  # no value depends on it

POSITIONS = {  # d7, d14, d16, d18, d22
    1: (12.66, 3.5, 1.62, 3.28, 0.590281),
    2: (7.58, 8.27, 4.41, 0.8, 0.589157),
    3: (0.5, 6.87, 11.45, 2.24, 0.586159),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -0.00016899, -4.1581e-06, 5.5935e-09),
    9: (0.0, -0.00015155, -1.2743e-06, 0.0),
    10: (0.0, 0.00014142, 0.0, 0.0),
    17: (0.0, -0.0008957, 0.0, 0.0),
    18: (0.0, 1.6883e-05, 4.6079e-06, -4.242e-08),
}  # fmt: skip


def rows(d7, d14, d16, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.8, 1.80442),  # 1
        (7.578, 2.02, None),
        (0.0, 6.8, 1.834),
        (0.0, 0.2, None),
        (19.353, 0.7, 1.6),  # 5
        (10.896, 1.36, 1.85),
        (23.482, d7, None),
        (0.0, 0.5, None),
        (8.009, 2.0, 1.60093),
        (-29.525, 1.18, None),  # 10
        (5.749, 1.58, 1.48755),
        (14.647, 0.6, 1.80599),
        (3.318, 1.2, 1.53964),
        (4.985, d14, None),
        (11.279, 1.3, 1.61999),  # 15
        (24.161, d16, None),
        (-10.317, 1.8, 1.63515),
        (-6.726, d18, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.51, None),  # 20
        (0.0, 0.3, 1.51633),
        (0.0, d22, None),  # 22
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
