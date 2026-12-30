"""Zoom lens, 17 elements, 16 to 42 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 0.8  # no value depends on it

POSITIONS = {  # d10, d17, d22, d31
    1: (29.37, 2.73, 30.0, 39.99),
    2: (9.57, 31.58, 19.92, 41.02),
    3: (1.99, 54.18, 1.94, 43.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.93169e-06, -2.07535e-10, 5.80702e-13, -3.53624e-16, 1.73149e-19),
    16: (0.0, -1.58493e-06, 4.93078e-09, -1.62831e-11, 2.94648e-14, -2.40387e-17),
    17: (0.0, -8.21603e-07, 5.37705e-09, -1.82082e-11, 3.38552e-14, -2.74747e-17),
}  # fmt: skip


def rows(d10, d17, d22, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (76.00463, 3.5, 1.772499),  # 1
        (28.48353, 22.08135, None),
        (-205.17955, 2.5, 1.651597),
        (46.49354, 2.75498, None),
        (44.98637, 4.94085, 1.654115),  # 5
        (77.25988, 13.54376, None),
        (176.88727, 4.75286, 1.717362),
        (-183.64728, 3.80595, None),
        (-78.4572, 2.5, 1.58913),
        (282.67057, d10, None),  # 10
        (122.74585, 6.17776, 1.59522),
        (-164.35557, 0.2, None),
        (-916.62183, 2.0, 1.805181),
        (75.71908, 7.69391, 1.496999),
        (-107.18472, 0.2, None),  # 15
        (72.03817, 8.00176, 1.583126),
        (-101.14319, d17, None),
        (-58.31172, 1.0, 1.58913),
        (86.61403, 2.0, None),
        (-124.67051, 1.0, 1.834),  # 20
        (45.32366, 4.3721, 1.85478),
        (-175.42974, d22, None),
        (0.0, 0.98743, None),
        (46.68453, 4.11669, 1.696797),
        (-605.86282, 11.14904, None),  # 25
        (108.99092, 1.2, 1.654115),
        (23.80112, 5.38307, 1.496999),
        (-98.53064, 6.75821, None),
        (73.61813, 5.17741, 1.43875),
        (-27.50019, 1.2, 1.720467),  # 30
        (-129.61057, d31, None),  # 31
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
