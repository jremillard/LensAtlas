"""Zoom lens, 16 elements, 35.752 to 101.449 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d22, d28, d32
    1: (1.238, 12.007, 12.741, 0.55, 41.256854),
    2: (8.371, 6.705, 6.219, 17.32, 41.256489),
    3: (17.599, 0.755, 0.65, 28.607, 41.255184),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -2.8346e-06, -7.4005e-09, 6.4497e-11, -7.8353e-14),
    25: (0.0, -3.0209e-06, -8.2884e-09, 3.1131e-11, -6.8975e-14),
}  # fmt: skip


def rows(d5, d15, d22, d28, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (147.7548, 1.3767, 1.80518),  # 1
        (59.0165, 8.063, 1.6968),
        (-275.5833, 0.1, None),
        (40.1633, 4.8802, 1.497),
        (152.428, d5, None),  # 5
        (70.6387, 1.042, 1.863),
        (21.1892, 4.022, None),
        (-1550.4041, 1.0408, 1.755),
        (41.1748, 0.0714, None),
        (25.4275, 2.4934, 1.84666),  # 10
        (59.4228, 2.8518, None),
        (-33.4219, 0.95, 1.691),
        (40.9927, 0.1, None),
        (43.1288, 1.923, 1.84666),
        (213.8119, d15, None),  # 15
        (0.0, 0.355, None),
        (85.9562, 2.2153, 1.835),
        (-90.9969, 0.0583, None),
        (73.2393, 1.9717, 1.835),
        (-261.32, 2.5097, None),  # 20
        (-33.3229, 0.9624, 1.7552),
        (-332.3292, d22, None),
        (43.0189, 4.1327, 1.81554),
        (-72.9896, 1.8213, None),
        (-7770.1032, 2.4724, 1.80518),  # 25
        (31.5163, 2.601, None),
        (520.4069, 2.6576, 1.741),
        (-60.4719, d28, None),
        (66.1954, 4.2625, 1.741),
        (-761.1899, 3.0164, None),  # 30
        (-46.5444, 1.7591, 1.84666),
        (-62.7331, d32, None),  # 32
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
