"""Projection zoom lens, 14 elements, 5.79 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20  # not given in the patent
EPD = 0.29  # no value depends on it

POSITIONS = {  # d14, d20, d31
    1: (7.84, 3.41, 0.12294),
    2: (7.54, 3.71, 0.128663),
    3: (8.43, 2.81, 0.1283451),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 1.2775e-05, -5.1918e-09, 6.0442e-14, 1.2162e-15, -4.8639e-19, 6.1646e-23, 2.1296e-28, -1.4476e-32, 6.2875e-36),
    2: (-3.42446, -4.3475e-06, 3.68e-08, -3.4962e-11, 3.1062e-14, -6.1804e-17, 6.8033e-20, -1.3374e-23, 1.4743e-27, 3.0334e-32),
    5: (0.0, 5.7978e-06, 7.8597e-10, -1.2161e-11, -7.8574e-15, 6.6198e-19, 3.8943e-20, -7.0435e-24, 1.8022e-26, 6.3585e-29),
    6: (0.00194, 2.1782e-05, -6.6729e-08, -6.139e-11, -1.2416e-13, -1.4161e-17, 1.0667e-18, -3.538e-22, 5.2031e-24, -2.4273e-26),
    29: (-2.23382, 3.7197e-05, 3.7704e-07, -2.1106e-09, 1.5193e-11, -8.4355e-16, 4.0753e-21, -1.1916e-25, 0.0, 0.0),
}  # fmt: skip


def rows(d14, d20, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (-60.794, 6.5, 1.5247),  # 1
        (57.885, 17.8, None),
        (47.74, 1.5, 2.0027),
        (31.084, 3.2, None),
        (39.495, 1.6, 1.5247),  # 5
        (19.532, 17.4, None),
        (-59.155, 5.2, 1.8042),
        (-118.792, 0.3, None),
        (319.148, 4.2, 1.7174),
        (-89.771, 1.1, None),  # 10
        (-64.737, 5.6, 1.7128),
        (37.092, 1.8, None),
        (35.324, 15.0, 1.6961),
        (-104.779, d14, None),
        (25.978, 1.5, 1.7725),  # 15
        (14.988, 2.3, None),
        (29.227, 6.0, 1.7706),
        (3486.594, 1.5, None),
        (-37.353, 10.2, 1.497),
        (-20.357, d20, None),  # 20
        (0.0, 2.9, None),
        (-18.854, 1.5, 1.834),
        (-227.742, 0.3, None),
        (22.339, 5.0, 1.497),
        (-29.173, 0.6, None),  # 25
        (34.431, 1.5, 1.9229),
        (18.496, 0.3, None),
        (18.02, 8.7, 1.5168),
        (-25.0, 24.0, None),
        (0.0, 1.1, 1.516798),  # 30
        (0.0, d31, None),  # 31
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
