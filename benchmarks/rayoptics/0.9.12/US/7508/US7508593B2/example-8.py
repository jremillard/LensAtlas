"""Zoom lens, 14 elements, 6.45 to 62.52 mm, f/3.47 to 4.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d18, d25, d28
    1: (0.7, 12.84, 15.57, 4.88, 11.85),
    2: (8.09, 5.45, 7.34, 12.22, 12.68),
    3: (13.04, 0.5, 0.5, 28.73, 3.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -7.17081e-06, -1.49746e-07, 1.35315e-11, -6.79509e-13),
    8: (0.0, 4.43943e-06, -2.29259e-07, 9.40226e-10, -2.12773e-12),
    10: (0.0, -0.000262256, -1.74494e-06, -2.17998e-09, -1.08739e-09),
    19: (0.0, -0.000133519, 3.00014e-06, -1.44178e-07, 2.64796e-09),
    20: (0.0, 8.41243e-05, 3.52323e-06, -1.74137e-07, 3.23663e-09),
    28: (0.0, 0.000244471, -9.76638e-08, 9.98125e-08, -2.25926e-09),
}  # fmt: skip


def rows(d8, d13, d18, d25, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (-72.969, 1.27, 1.92286),  # 1
        (29.773, 1.66, None),
        (0.0, 20.0, 2.00069),
        (0.0, 0.2, None),
        (118.788, 3.03, 1.6968),  # 5
        (-41.882, 0.2, None),
        (20.258, 4.33, 1.6935),
        (-228.209, d8, None),
        (-167.187, 1.0, 1.8061),
        (7.942, 1.6, None),  # 10
        (26.93, 0.75, 1.834),
        (10.513, 2.29, 1.92286),
        (28.599, d13, None),
        (25.33, 1.8, 1.92286),
        (-270.033, 0.5, None),  # 15
        (0.0, 2.41, None),
        (-18.853, 0.76, 1.834),
        (219.519, d18, None),
        (11.5, 4.09, 1.497),
        (-16.31, 0.2, None),  # 20
        (32.783, 2.15, 1.48749),
        (-45.231, 0.2, None),
        (68.449, 3.2, 1.6968),
        (-10.578, 0.68, 1.834),
        (17.152, d25, None),  # 25
        (-13.105, 0.63, 1.834),
        (19.391, 4.02, 1.58313),
        (-8.344, d28, None),
        (0.0, 0.75, 1.51633),
        (0.0, 0.5, None),  # 30
        (0.0, 0.5, 1.51633),
        (0.0, 0.36, None),  # 32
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
