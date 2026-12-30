"""Zoom lens, 13 elements, 1 to 32.965 mm, f/3.42 to 7.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d13, d21, d23
    1: (0.16548, 6.38832, 0.39352, 2.38321),
    2: (5.36157, 1.7221, 3.44973, 1.61509),
    3: (9.39664, 0.40187, 3.18905, 3.62632),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 0.00281267, -0.000234332, -7.72363e-05, 6.22987e-06),
    7: (0.0, -0.00280003, 0.0, 0.0, 0.0),
    15: (-0.3362, -0.00693015, 0.0, 0.0, 0.0),
    16: (0.0, 0.0151906, -0.00152515, 0.000459659, 0.0),
    23: (0.0, -0.000235558, 0.000655486, -0.009303, 0.0),
    24: (2.2923, -0.00846026, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (16.70322, 0.22458, 1.85026),  # 1
        (8.14611, 0.82738, 1.497),
        (-84.03805, 0.02364, None),
        (8.38065, 0.62645, 1.603),
        (68.95895, d5, None),  # 5
        (63.57118, 0.1182, 1.79063),
        (1.54056, 0.9314, None),
        (-3.04603, 0.1182, 1.83481),
        (-39.872, 0.02364, None),
        (4.48765, 0.50825, 1.92286),  # 10
        (-5.31701, 0.09929, None),
        (-3.16089, 0.1182, 1.7859),
        (115.44226, d13, None),
        (0.0, 0.16548, None),
        (1.58783, 0.57917, 1.618806),  # 15
        (-6.9553, 0.02364, None),
        (2.70168, 0.41369, 1.497),
        (-6.50256, 0.09456, 1.881003),
        (1.35782, 0.09456, None),
        (2.16368, 0.46097, 1.497),  # 20
        (-4.45314, d21, None),
        (5.04296, 0.16548, 1.497),
        (1.77689, d23, None),
        (2.56283, 0.49643, 1.5311),
        (47.27909, 0.14184, None),  # 25
        (0.0, 0.16784, 1.5168),
        (0.0, 0.20093, None),  # 27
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
