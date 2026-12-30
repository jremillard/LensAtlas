"""Zoom lens, 16 elements, 28.8 to 194 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d20, d26, d30
    1: (1.2, 6.3168, 48.6945, 39.3624, 4.1192, 37.998812),
    2: (21.3652, 10.3779, 24.4182, 9.9075, 17.6429, 53.931834),
    3: (35.1808, 10.9779, 10.0532, 2.1357, 10.0228, 69.325346),
    4: (40.1525, 14.2604, 1.75, 1.6, 3.4848, 76.40053),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-10.0, 8.4027e-07, -3.691e-10, 8.1779e-13, -5.1312e-16),
    21: (0.4956, -2.9113e-06, -1.4238e-09, 7.2661e-13, -3.7414e-15),
}  # fmt: skip


def rows(d6, d11, d14, d20, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (144.3739, 1.5, 1.92286),  # 1
        (76.4298, 1.0, None),
        (77.6169, 11.25, 1.59318),
        (-758.9875, 0.1, None),
        (68.2287, 7.2, 1.7433),  # 5
        (261.7709, d6, None),
        (766.3932, 1.2, 1.81474),
        (32.5037, 7.7, None),
        (-127.6918, 0.9, 1.8042),
        (37.3748, 5.5, 1.92286),  # 10
        (-723.9893, d11, None),
        (-49.1806, 1.0, 1.7433),
        (100.7266, 2.55, 1.92286),
        (1613.098, d14, None),
        (0.0, 0.7, None),  # 15
        (937.6925, 3.35, 1.62041),
        (-88.4816, 0.1, None),
        (50.2171, 9.8, 1.49782),
        (-50.5734, 1.0, 1.834),
        (-4649.7697, d20, None),  # 20
        (89.6907, 5.7, 1.72),
        (-115.3692, 5.35, None),
        (71.8816, 12.0, 1.59318),
        (-50.3051, 0.1, None),
        (-104.4284, 4.0, 1.834),  # 25
        (34.2193, d26, None),
        (127.2351, 4.85, 1.717),
        (-74.6444, 3.0, None),
        (-45.5316, 1.0, 1.835),
        (-72.1972, d30, None),  # 30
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
