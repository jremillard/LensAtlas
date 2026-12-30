"""Zoom lens, 17 elements, 13.523 to 31.84 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.68  # no value depends on it

POSITIONS = {  # d2, d9, d12, d23, d26
    1: (0.788, 30.779, 17.101, 3.282, 4.135),
    2: (15.133, 11.625, 8.943, 10.208, 5.848),
    3: (35.569, 1.407, 2.48, 18.177, 9.679),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 3.0531e-06, -1.3636e-08, 3.7746e-11, -8.0488e-14, 6.1887e-17),
    6: (0.0, -4.0945e-06, -2.235e-08, 4.9643e-11, -1.4492e-13, 1.3596e-16),
    13: (0.0, -2.6484e-06, -9.522e-10, 1.1041e-13, 4.96e-15, 0.0),
    14: (0.0, 3.9315e-06, 3.3168e-11, 6.2671e-12, 0.0, 0.0),
    29: (0.0, -4.5997e-05, 3.3884e-08, 2.7172e-10, -9.2364e-13, 0.0),
    30: (0.0, -3.7755e-05, 6.3789e-08, 1.2351e-10, -5.4968e-13, 0.0),
}  # fmt: skip


def rows(d2, d9, d12, d23, d26):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (100.067, 6.789, 1.62041),  # 1
        (215.454, d2, None),
        (116.796, 3.02, 1.834),
        (25.496, 11.616, None),
        (131.299, 2.626, 1.5827),  # 5
        (31.107, 9.581, None),
        (-53.65, 1.983, 1.497),
        (61.216, 5.271, 2.001),
        (-1312.991, d9, None),
        (68.173, 1.733, 1.59349),  # 10
        (35.55, 4.652, 1.69895),
        (90.896, d12, None),
        (99.408, 4.315, 1.58313),
        (-157.038, 3.527, None),
        (0.0, 5.649, None),  # 15
        (-67.509, 1.969, 1.7495),
        (73.063, 9.835, 1.59282),
        (-58.784, 0.197, None),
        (79.687, 11.48, 1.497),
        (-50.625, 0.197, None),  # 20
        (53.062, 2.101, 1.8061),
        (23.587, 13.086, 1.59282),
        (-315.551, d23, None),
        (313.378, 1.26, 1.762),
        (17.269, 3.691, 1.84666),  # 25
        (24.841, d26, None),
        (32.472, 11.544, 1.497),
        (-28.818, 0.78, None),
        (-96.742, 2.232, 1.8061),
        (-1312.991, 19.85, None),  # 30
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
