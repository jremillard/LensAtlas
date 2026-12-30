"""Zoom lens, 5 elements, 25.75 to 72.82 mm, f/5.8 to 7.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d11
    1: (2.551, 8.49, 5.94),
    2: (5.042, 5.999, 11.54),
    3: (7.12, 3.921, 18.69),
    4: (8.838, 2.203, 27.87),
    5: (10.247, 0.794, 39.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (0.4330002, -3.3955e-05, -8.0185e-07, 2.6477e-08, 1.5907e-09, -1.8228e-10, 4.411e-12, 1.2874e-14, -1.0756e-15),
    9: (-0.8711596, 0.00011431, 3.5324e-07, 1.4379e-07, -8.9718e-09, 1.0087e-10, 5.2467e-12, -1.6569e-13, 1.3787e-15),
    10: (-0.632922, 0.00012608, 1.5966e-06, -5.0007e-08, 7.3404e-10, -1.117e-11, 5.3055e-14, 1.2317e-15, -1.3001e-17),
}  # fmt: skip


def rows(d5, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (10.555, 2.325, 1.604),  # 1
        (100.981, 0.5, None),
        (-125.137, 1.0, 1.792),
        (24.2399, 2.72, None),
        (0.0, d5, None),  # 5
        (-6.7132, 0.941, 1.503),
        (-9.6687, 0.2, None),
        (23.5706, 4.337, 1.502),
        (-10.1059, d9, None),
        (-10.2561, 1.7, 1.586),  # 10
        (150.74, d11, None),  # 11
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
print(json.dumps(out))
