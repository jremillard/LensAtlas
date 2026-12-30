"""Zoom lens, 17 elements, 13.523 to 31.841 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.68  # no value depends on it

POSITIONS = {  # d2, d9, d12, d23, d26
    1: (0.788, 28.546, 17.745, 3.282, 4.229),
    2: (14.699, 10.865, 8.268, 11.336, 5.389),
    3: (35.498, 1.313, 2.231, 19.931, 10.582),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 6.7221e-06, -4.9739e-08, 1.6717e-10, -3.0099e-13, 1.9512e-16),
    6: (0.0, -1.535e-06, -7.1845e-08, 2.3071e-10, -4.9018e-13, 3.497e-16),
    13: (0.0, -2.1289e-06, -7.4781e-09, -9.73e-12, -1.0329e-14, 0.0),
    14: (0.0, 5.5325e-06, -4.2433e-09, -1.1445e-11, 0.0, 0.0),
    29: (0.0, -8.4066e-06, -3.7917e-08, 2.162e-10, -5.7588e-13, 0.0),
    30: (0.0, 2.5904e-06, -3.7773e-08, 2.4271e-10, -5.6888e-13, 0.0),
}  # fmt: skip


def rows(d2, d9, d12, d23, d26):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (120.349, 7.245, 1.65844),  # 1
        (304.573, d2, None),
        (130.126, 2.889, 1.834),
        (25.497, 10.246, None),
        (68.724, 2.626, 1.58313),  # 5
        (27.12, 10.723, None),
        (-48.807, 1.983, 1.497),
        (65.917, 5.653, 2.001),
        (-558.712, d9, None),
        (71.205, 1.72, 1.59349),  # 10
        (31.3, 5.199, 1.8061),
        (70.544, d12, None),
        (62.104, 4.709, 1.58313),
        (-278.076, 3.837, None),
        (0.0, 4.328, None),  # 15
        (-91.521, 1.969, 1.91082),
        (55.705, 12.84, 1.59282),
        (-59.969, 0.263, None),
        (100.302, 11.772, 1.497),
        (-42.615, 0.263, None),  # 20
        (48.372, 2.101, 1.8061),
        (23.552, 11.412, 1.59282),
        (277.374, d23, None),
        (122.542, 1.26, 1.762),
        (17.097, 3.819, 1.84666),  # 25
        (24.864, d26, None),
        (27.555, 10.868, 1.497),
        (-33.889, 0.803, None),
        (-79.129, 2.101, 1.8086),
        (-6330.53, 19.85, None),  # 30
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
