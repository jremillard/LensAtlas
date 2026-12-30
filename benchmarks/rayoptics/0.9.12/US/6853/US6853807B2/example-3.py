"""Zoom lens, 6 elements, 6 to 17.3 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.3  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15, d17
    1: (21.244, 3.714, 1.5, 6.683, 0.997212),
    2: (4.06, 12.381, 9.644, 7.055, 0.996208),
    3: (0.6, 9.898, 21.642, 1.0, 0.993199),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.4017e-06, 2.9455e-06, -3.0412e-08, 1.2502e-11),
    2: (0.0, -0.00018797, -3.8877e-06, 3.4374e-07, -6.3589e-09),
    8: (0.0, 0.00058124, 3.3012e-05, -4.5331e-06, 1.7297e-07),
    9: (0.0, 0.0013667, 7.9666e-05, -9.723e-06, 7.7035e-07),
    15: (0.0, 6.3869e-05, -7.1764e-05, 3.6999e-06, -6.6315e-07),
}  # fmt: skip


def rows(d4, d9, d11, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-72.486, 1.2, 1.4931),  # 1
        (8.054, 2.476, None),
        (0.0, 9.0, 1.84666),
        (0.0, d4, None),
        (6.766, 2.652, 1.79719),  # 5
        (17.43, 1.0, None),
        (0.0, 0.686, None),
        (93.83, 0.8, 1.84666),
        (12.44, d9, None),
        (22.538, 2.473, 1.4931),  # 10
        (-15.873, d11, None),
        (-11.841, 0.8, 1.84666),
        (-27.408, 0.1, None),
        (16.037, 2.349, 1.72904),
        (-57.477, d15, None),  # 15
        (0.0, 2.0, 1.5168),
        (0.0, d17, None),  # 17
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
