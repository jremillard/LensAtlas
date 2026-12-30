"""Zoom lens, 14 elements, 46.033 to 244.108 mm, f/4.503 to 5.803. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d20, d26
    1: (2.013, 26.246, 14.518, 22.500551),
    2: (42.899, 7.048, 11.301, 20.462672),
    3: (57.958, 2.761, 2.0, 53.560449),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -1.6918e-05, -1.6655e-07, 3.7966e-09, -4.1683e-11),
    15: (0.0, 3.2039e-05, -1.3989e-07, 3.4015e-09, -4.1795e-11),
    26: (0.0, -7.9128e-05, -1.1801e-07, -5.6666e-09, 4.5083e-11),
}  # fmt: skip


def rows(d5, d9, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (83.116, 1.2, 1.84666),  # 1
        (61.624, 5.231, 1.497),
        (-1938.821, 0.2, None),
        (58.96, 3.87, 1.497),
        (163.299, d5, None),  # 5
        (999.055, 0.8, 1.83481),
        (18.967, 3.145, None),
        (21.882, 2.102, 1.92286),
        (36.63, d9, None),
        (0.0, 3.341, None),  # 10
        (-81.059, 0.81, 1.8061),
        (15.858, 2.642, 1.84666),
        (59.248, 2.0, None),
        (17.551, 4.0, 1.58313),
        (-135.234, 2.177, None),  # 15
        (57.71, 0.8, 1.91082),
        (14.854, 4.01, 1.497),
        (-77.181, 0.811, None),
        (40.057, 3.298, 1.497),
        (-26.913, d20, None),  # 20
        (53.346, 0.8, 1.7725),
        (10.711, 3.326, None),
        (32.321, 2.734, 1.6727),
        (-22.395, 1.258, None),
        (-16.957, 0.8, 1.7432),  # 25
        (-168.879, d26, None),  # 26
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
