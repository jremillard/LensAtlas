"""Zoom lens, 12 elements, 1 to 14.1 mm, f/2.87 to 4.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d12, d15, d18, d25
    1: (0.1678, 4.0083, 1.5177, 1.9383, 0.2797, 0.174278),
    2: (2.8643, 1.6946, 1.1371, 1.3766, 1.7783, 0.174609),
    3: (4.4582, 0.6643, 0.9978, 1.5101, 2.5404, 0.174791),
    4: (5.2298, 0.4848, 0.2238, 2.2643, 2.6895, 0.173921),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -0.00653874, 0.0021774, -0.00274308, 0.00146361),
    16: (0.0, -0.00650301, -0.0152271, 0.026766, -0.015891),
    19: (0.0, -0.0076559, 0.0169151, -0.0265411, 0.0148085),
}  # fmt: skip


def rows(d5, d11, d12, d15, d18, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (11.8755, 0.27, 1.90366),  # 1
        (6.098, 1.063, 1.497),
        (-25.3794, 0.037, None),
        (5.6445, 0.664, 1.603),
        (33.0745, d5, None),  # 5
        (4.4007, 0.131, 1.755),
        (1.3753, 0.714, None),
        (-2.0338, 0.112, 1.8042),
        (4.3617, 0.186, None),
        (4.4197, 0.263, 1.94596),  # 10
        (-38.6035, d11, None),
        (0.0, d12, None),
        (3.4753, 0.541, 1.6935),
        (-3.4928, 0.112, 1.84666),
        (-7.7852, d15, None),  # 15
        (-8.6037, 0.338, 1.58913),
        (-1.5317, 0.075, 1.90366),
        (-2.3089, d18, None),
        (7.2565, 0.093, 1.834),
        (2.797, 0.653, None),  # 20
        (2.5288, 0.405, 1.603),
        (0.0, 0.093, None),
        (0.0, 1.679, None),
        (0.0, 0.149, 1.5168),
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
