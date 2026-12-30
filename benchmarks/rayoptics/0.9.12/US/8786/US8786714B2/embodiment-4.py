"""Zoom lens, 11 elements, 5.36 to 17.1 mm, f/1.441 to 2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.27  # no value depends on it

POSITIONS = {  # d3, d9, d19, d21, d25
    1: (1.11, 14.76, 4.6, 2.0, 0.6),
    2: (5.2, 5.74, 10.66, 1.56, 0.62),
    3: (10.5, 0.8, 13.2, 3.49, 0.63),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.0, -0.0001274482, 1.487297e-06, -6.581816e-09, 0.0),
    5: (-0.851054, 4.882444e-05, -1.53328e-06, 6.000471e-08, 0.0),
    10: (1.150879, -0.0001090996, 2.897069e-08, 0.0, 0.0),
    11: (9.841687, 2.591487e-05, 1.026153e-06, 7.571405e-09, 0.0),
    18: (-0.973838, -0.0001193225, 0.0, 0.0, 0.0),
    19: (-0.965998, 0.0002962936, 0.0, 0.0, 0.0),
    20: (-3.668189, 0.0005619275, 1.053851e-06, -1.046949e-07, 6.007737e-09),
    21: (50.0, 0.0005266573, -7.631143e-06, 1.701526e-07, 3.556697e-09),
}  # fmt: skip


def rows(d3, d9, d19, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (24.996, 0.8, 1.946),  # 1
        (17.515, 3.88, 1.883),
        (71.697, d3, None),
        (100.0, 1.0, 1.85),
        (5.516, 4.54, None),  # 5
        (-21.0, 0.6, 1.437),
        (32.589, 0.1, None),
        (17.519, 1.79, 2.003),
        (97.872, d9, None),
        (12.273, 2.29, 1.85),  # 10
        (-106.442, 0.1, None),
        (6.774, 2.65, 1.437),
        (38.754, 0.45, 1.847),
        (6.86, 1.76, None),
        (0.0, 2.34, None),  # 15
        (-11.822, 0.5, 1.847),
        (-90.0, 0.1, None),
        (12.47, 2.0, 1.69),
        (-13.986, d19, None),
        (10.781, 2.5, 1.543),  # 20
        (123.916, d21, None),
        (0.0, 0.3, 1.517),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.517),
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
