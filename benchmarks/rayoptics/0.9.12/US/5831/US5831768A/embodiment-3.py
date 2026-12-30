"""Zoom lens, 13 elements, 38.8048 to 146.9313 mm, f/4 to 9.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d19, d25
    1: (2.1349, 4.3329, 2.5741, 16.5467, 9.4386),
    2: (12.7708, 2.2819, 4.6251, 9.0592, 30.9864),
    3: (25.6207, 1.2558, 5.6512, 2.5116, 65.9288),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -2.0952e-05, -2.2066e-07, 3.5334e-09, -5.2491e-11),
}  # fmt: skip


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (73.1332, 4.019, 1.5186),  # 1
        (-46.6612, 1.381, 1.86074),
        (-76.0467, d3, None),
        (-42.2187, 1.13, 1.79668),
        (21.9169, 0.88, None),  # 5
        (18.4144, 3.14, 1.78472),
        (-163.2882, 1.13, None),
        (-19.9737, 1.13, 1.79668),
        (-130.7137, d9, None),
        (-382.1379, 2.135, 1.5186),  # 10
        (-18.9181, d11, None),
        (0.0, 2.26, None),
        (-47.6819, 1.256, 1.58518),
        (-62.7907, 0.628, None),
        (25.6916, 3.14, 1.48749),  # 15
        (-15.6352, 1.256, 1.86074),
        (-26.6752, 1.507, None),
        (-24.217, 1.507, 1.49108),
        (-20.6574, d19, None),
        (-50.111, 3.265, 1.80518),  # 20
        (-19.9206, 0.251, None),
        (-37.0495, 1.256, 1.84042),
        (-76.7513, 3.893, None),
        (-14.3845, 1.507, 1.77279),
        (-460.6413, d25, None),  # 25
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
