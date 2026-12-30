"""Zoom lens, 10 elements, 38.9 to 152 mm, f/4.569 to 13.157. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d11, d14, d20
    1: (2.08386, 1.64992, 3.05008, 9.0, 7.04),
    2: (7.31022, 1.77703, 2.8813, 3.99218, 26.015),
    3: (10.29067, 1.83163, 2.89011, 0.73309, 63.796),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.9526e-05, -1.4626e-07, 1.259e-09, -1.3293e-11),
    7: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    10: (0.0, -4.1413e-05, 7.1824e-07, -4.907e-08, 9.3592e-10),
    14: (0.0, 2.8041e-05, -1.8088e-06, 5.2892e-08, -1.1802e-09),
    15: (0.0, 0.00016762, 3.4046e-08, 1.2657e-09, 3.6134e-11),
    18: (0.0, 1.5852e-05, -1.6358e-07, 8.9669e-10, -1.0195e-11),
}  # fmt: skip


def rows(d6, d8, d11, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-24.9882, 0.45, 1.788),  # 1
        (-44.9958, 0.1025, None),
        (14.4174, 2.8003, 1.497),
        (-27.6222, 0.077, None),
        (-25.9905, 0.77, 1.801),  # 5
        (-37.5232, d6, None),
        (-654.146, 0.9, 1.788),
        (13.2682, d8, None),
        (0.0, 0.6, None),
        (15.4357, 1.6, 1.84666),  # 10
        (-4837.0, d11, None),
        (38.722, 1.1, 1.80518),
        (9.6623, 4.8575, 1.497),
        (-12.3131, d14, None),
        (-9.9433, 1.1186, 1.788),  # 15
        (-256.9877, 0.1815, None),
        (-144.9281, 5.4395, 1.84666),
        (-16.3931, 0.5003, None),
        (-15.3585, 1.4148, 1.788),
        (-157.6784, d20, None),  # 20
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
