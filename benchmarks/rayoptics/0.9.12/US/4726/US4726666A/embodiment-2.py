"""Zoom lens, 8 elements, 36.21 to 68.38 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (36.61, 38.641458),
    2: (16.96, 47.300738),
    3: (4.99, 57.259764),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    15: (27.5664, -2.97864e-05, 5.19308e-07, 1.00146e-08, 5.50329e-12, 3.81699e-12),
    16: (6.08956, -5.7632e-06, 3.61046e-07, -3.855e-09, 3.49243e-10, -4.24563e-12),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (88.271, 1.4, 1.72342),  # 1
        (23.622, 4.3, None),
        (67.232, 1.4, 1.8061),
        (35.092, 2.4, None),
        (28.985, 3.9, 1.80518),  # 5
        (68.901, d6, None),
        (18.155, 3.9, 1.62299),
        (85.686, 0.2, None),
        (19.335, 3.6, 1.51633),
        (59.14, 0.4, None),  # 10
        (111.728, 4.5, 1.80518),
        (12.753, 1.6, None),
        (16.168, 3.5, 1.72825),
        (37.823, 2.1, None),
        (-39.999, 1.5, 1.492),  # 15
        (-46.267, d16, None),  # 16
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
