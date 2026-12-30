"""Zoom lens, 6 elements, 3.333 to 5.8802 mm, f/2.7964 to 3.6695. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.17  # no value depends on it

POSITIONS = {  # d3, d6, d12, d16
    1: (1.44628, 5.77777, 2.72369, 0.5),
    2: (3.13706, 2.55314, 4.25753, 0.5),
    3: (3.0659, 0.85, 6.03184, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00060691, -2.3148e-06, 2.2461e-07, -1.5913e-09),
    4: (0.0, -0.00059404, -1.08e-05, -2.043e-06, 0.0),
    8: (0.0, -0.00093671, -1.4229e-05, -4.4263e-06, 0.0),
    10: (0.0, -0.0022694, -9.8246e-05, -2.1362e-05, 0.0),
    12: (0.0, 0.00015047, -0.00011013, 7.591e-06, 0.0),
}  # fmt: skip


def rows(d3, d6, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-8.21, 3.5, 1.8061),  # 1
        (0.0, 3.5, 1.8061),
        (0.0, d3, None),
        (-8.02, 1.34, 1.5891),
        (7.31, 1.11, 1.7552),  # 5
        (79.63, d6, None),
        (0.0, 0.1, None),
        (3.96, 3.0, 1.4875),
        (-36.76, 1.14, None),
        (8.53, 1.62, 1.6204),  # 10
        (-3.96, 3.0, 1.74),
        (69.04, d12, None),
        (0.0, 1.44, 1.5477),
        (0.0, 0.2, None),
        (0.0, 0.6, 1.5163),  # 15
        (0.0, d16, None),  # 16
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
