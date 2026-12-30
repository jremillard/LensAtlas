"""Zoom lens, 9 elements, 1 to 7.6 mm, f/2 to 2.261. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # d3, d8, d11, d15, d19
    1: (0.14, 2.31, 0.96, 0.45, 0.1342452),
    2: (1.35, 1.1, 0.63, 0.79, 0.1215849),
    3: (2.06, 0.39, 0.96, 0.45, 0.124442),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.7388, 0.006012, -0.0001403, -0.0001777, 3.41e-05),
    10: (-0.275, -0.07594, 0.00262, 0.002379, -0.01201),
    16: (0.9832, -0.06598, 0.1253, 0.1077, -1.117),
}  # fmt: skip


def rows(d3, d8, d11, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (2.861, 0.14, 1.84666),  # 1
        (1.885, 0.96, 1.6691),
        (-11.441, d3, None),
        (6.177, 0.069, 1.883),
        (1.177, 0.388, None),  # 5
        (-1.145, 0.069, 1.51633),
        (0.99, 0.242, 1.84666),
        (2.24, d8, None),
        (0.0, 0.18, None),
        (1.185, 0.604, 1.58313),  # 10
        (54.494, d11, None),
        (1.098, 0.05, 1.84666),
        (0.691, 0.04, None),
        (0.749, 0.397, 1.48749),
        (-2.166, d15, None),  # 15
        (-2.317, 0.075, 1.8061),
        (16.737, 0.377, None),
        (0.0, 0.604, 1.51633),
        (0.0, d19, None),  # 19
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
