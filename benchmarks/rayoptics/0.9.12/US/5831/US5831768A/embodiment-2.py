"""Zoom lens, 13 elements, 38.805 to 146.931 mm, f/3.96 to 9.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d19, d25
    1: (2.1349, 4.3337, 2.5733, 13.6225, 9.416531),
    2: (17.6333, 2.8045, 4.1025, 5.1508, 33.432093),
    3: (24.5778, 1.2553, 5.6517, 1.0735, 62.009177),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -3.1755e-06, 2.9219e-08, -8.2462e-10, -2.1634e-11),
}  # fmt: skip


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (63.1212, 4.27, 1.5186),  # 1
        (-46.8523, 1.381, 1.86074),
        (-76.4097, d3, None),
        (-37.0295, 1.13, 1.79668),
        (24.7002, 0.88, None),  # 5
        (19.3306, 2.888, 1.78472),
        (-122.816, 0.927, None),
        (-22.3702, 1.13, 1.79668),
        (5400.1057, d9, None),
        (-1110.1994, 1.884, 1.5186),  # 10
        (-21.40936, d11, None),
        (0.0, 2.512, None),
        (35.9674, 1.884, 1.51823),
        (125.5814, 0.126, None),
        (29.3767, 3.767, 1.5186),  # 15
        (-13.8166, 1.256, 1.80518),
        (-24.3599, 0.377, None),
        (-34.7066, 1.884, 1.80518),
        (-51.3329, d19, None),
        (-55.9076, 3.265, 1.80518),  # 20
        (-17.5684, 0.166, None),
        (-26.1538, 1.256, 1.84042),
        (-83.4784, 4.229, None),
        (-12.376, 1.507, 1.77279),
        (-81.5024, d25, None),  # 25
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
