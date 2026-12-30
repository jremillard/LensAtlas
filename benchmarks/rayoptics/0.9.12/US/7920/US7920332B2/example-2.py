"""Zoom lens, 9 elements, 1 to 5.65 mm, f/3.51 to 5.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

POSITIONS = {  # d3, d9, d12, d15, d17, d19
    1: (0.078, 1.58, 0.606, 0.929, 0.302, 0.274476),
    2: (1.047, 0.68, 0.843, 1.7, 0.194, 0.274105),
    3: (2.016, 0.036, 1.27, 1.918, 0.194, 0.271062),
}

ASPHERES = {  # surface: K, A4, A6
    5: (0.3279, -0.0327493, -0.148551),
    11: (-0.9846, -0.0975031, -0.0631318),
    12: (0.0, -0.0250704, 0.0),
    15: (0.0, 0.226151, 0.137797),
    16: (0.0, 0.000219957, 0.0380373),
}  # fmt: skip


def rows(d3, d9, d12, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (3.0714, 0.117, 1.92286),  # 1
        (1.8622, 0.688, 1.835),
        (11.8814, d3, None),
        (3.8787, 0.126, 1.883),
        (0.8935, 0.37, None),  # 5
        (-5.1604, 0.087, 1.755),
        (1.7476, 0.106, None),
        (1.6441, 0.186, 1.94595),
        (3.3666, d9, None),
        (0.0, 0.408, None),  # 10
        (1.5001, 0.485, 1.59201),
        (-1.7442, d12, None),
        (-6.4928, 0.326, 1.883),
        (-0.716, 0.107, 1.7552),
        (2.5339, d15, None),  # 15
        (5.8347, 0.347, 1.618),
        (-2.6796, d17, None),
        (0.0, 0.181, 1.51633),
        (0.0, d19, None),  # 19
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
