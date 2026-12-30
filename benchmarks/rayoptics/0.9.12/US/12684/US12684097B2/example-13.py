"""Wide projection lens with intermediate picture. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 36
EPD = 0.25  # no value depends on it

POSITIONS = {  # d26, d29, d46, d51
    1: (97.97, 17.06, 2.04, 0.0084),
    2: (91.42, 19.3, 6.35, 0.0084),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-1.76148269, 0.001801408, -0.00010116779, 1.8909553e-06, 3.2663504e-07, -3.0480053e-08, 6.9046164e-10, 4.2703302e-11, -2.7774724e-12, 1.0610461e-14, 3.2668859e-15, -7.2784457e-17, -1.530771e-18, 6.7937597e-20, 2.4347839e-23, -2.6942451e-23, 2.0868791e-25, 4.0385228e-27, -4.9329621e-29),
    2: (-1.034882007, 0.0021138244, -0.00018918255, 9.8261065e-06, -1.1167955e-07, -1.2491117e-08, 6.8074773e-11, 6.1646832e-11, -2.8028719e-12, -4.3436779e-14, 5.7217691e-15, -6.0680576e-17, -4.654953e-18, 1.1227323e-19, 1.4127279e-21, -6.6219973e-23, 1.7144592e-25, 1.3644427e-26, -1.2901744e-28),
    23: (-2.038755, -2.8479294e-20, 5.1209362e-05, 3.2988477e-08, -1.3302072e-08, -1.6074171e-08, -7.0085836e-10, 1.3468934e-10, 2.1262782e-12, -5.2766109e-13, -1.2334888e-15, 1.1402691e-15, -4.0538079e-18, -1.3988931e-18, 8.1028512e-21, 9.1628228e-22, -5.8123085e-24, -2.4959807e-25, 1.5495162e-27),
    24: (-0.1432821, -6.7397429e-21, 6.8095081e-05, -1.2878167e-06, 9.4506273e-09, 1.4612975e-08, -2.6964442e-09, -5.5195598e-11, 1.9778962e-11, 4.8329217e-14, -7.9985943e-14, 4.7572315e-16, 1.9533e-16, -2.0504261e-18, -2.7698167e-19, 3.2810599e-21, 2.0398843e-22, -1.9045107e-24, -5.7748411e-26),
}  # fmt: skip


def rows(d26, d29, d46, d51):
    """Surfaces 1 to 51: radius (0 is flat), thickness, index."""
    return [
        (-32.5278, 5.6, 1.53158),  # 1
        (-403.8257, 3.5954, None),
        (48.4465, 1.8, 1.7725),
        (23.3214, 5.1653, None),
        (35.1492, 1.25, 1.84666),  # 5
        (18.1194, 4.6972, None),
        (31.109, 1.1, 1.7725),
        (14.1635, 16.6517, None),
        (-19.918, 6.8585, 1.48749),
        (-72.3758, 0.4322, None),  # 10
        (-48.424, 7.5285, 1.51742),
        (-31.0219, 2.5325, None),
        (85.3382, 2.2644, 1.80518),
        (-385.6206, 1.7376, None),
        (0.0, 11.4429, 1.7725),  # 15
        (-57.8548, 42.5973, None),
        (38.8616, 11.649, 1.497),
        (-34.8465, 1.3, 1.84666),
        (-191.503, 1.0032, None),
        (16819.5477, 1.25, 1.84666),  # 20
        (29.2677, 15.1802, 1.55032),
        (-41.209, 3.8446, None),
        (-48.5219, 3.9996, 1.51633),
        (-39.9999, 26.1572, None),
        (74.0952, 7.9993, 1.84666),  # 25
        (-388.502, d26, None),
        (46.8502, 1.0, 1.84666),
        (23.7772, 8.51, 1.762),
        (-222.9569, d29, None),
        (2090.4549, 1.0, 1.84666),  # 30
        (24.3397, 0.1612, None),
        (20.0737, 10.9594, 1.48749),
        (65.3789, 1.3319, None),
        (35.7917, 3.6513, 1.80518),
        (-66.5143, -2.746, None),  # 35
        (0.0, 8.918, None),
        (-18.3668, 1.2, 1.7725),
        (-28.5145, 3.68, None),
        (-38.3873, 4.3173, 1.48749),
        (-16.7966, 2.1687, None),  # 40
        (-15.4276, 1.0, 1.804),
        (46.9988, 0.0996, None),
        (50.1547, 6.4416, 1.497),
        (-27.8356, 1.891, None),
        (141.0154, 7.2984, 1.497),  # 45
        (-25.9496, d46, None),
        (108.8287, 4.0047, 1.65412),
        (-108.8287, 12.7, None),
        (0.0, 25.0, 1.51633),
        (0.0, 1.05, 1.51633),  # 50
        (0.0, d51, None),  # 51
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
