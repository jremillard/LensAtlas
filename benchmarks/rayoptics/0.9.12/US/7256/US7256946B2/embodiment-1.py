"""Zoom lens, 15 elements, 4.14 to 32.04 mm, f/2.9 to 3.93. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d14, d20, d24, d28, d30
    1: (1.0, 15.825, 1.0, 1.5, 1.99, 1.086686),
    2: (13.635, 4.981, 2.301, 7.142, 2.066, 1.073178),
    3: (32.628, 1.0, 3.448, 13.24, 1.0, 1.043545),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.0, 0.00015232, -9.9927e-07, 3.7251e-09, 2.397e-11),
    16: (-1.0, -0.00014993, -2.0729e-06, -7.376e-08, 0.0),
    17: (-1.0, 0.00015366, -3.0682e-06, -5.4526e-08, 0.0),
    23: (-1.0, -0.00078263, -2.1786e-05, 4.2785e-07, 0.0),
}  # fmt: skip


def rows(d5, d14, d20, d24, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (51.081, 1.0, 1.84666),  # 1
        (36.445, 3.96, 1.48749),
        (175.805, 0.1, None),
        (40.466, 3.5, 1.497),
        (219.467, d5, None),  # 5
        (300.0, 1.3, 1.805),
        (7.228, 4.8, None),
        (-9.396, 2.4, 1.84666),
        (-7.756, 1.0, 1.804),
        (-12.198, 0.1, None),  # 10
        (-27.523, 1.96, 1.84666),
        (-13.008, 0.41, None),
        (-10.143, 0.9, 1.83481),
        (-35.66, d14, None),
        (0.0, 0.8, None),  # 15
        (9.069, 4.0, 1.5254),
        (-13.504, 0.24, None),
        (-82.07, 2.54, 1.497),
        (-9.464, 1.05, 1.84666),
        (-12.363, d20, None),  # 20
        (-22.552, 3.17, 1.48749),
        (-9.481, 1.12, None),
        (-16.805, 1.0, 1.83824),
        (12.25, d24, None),
        (32.645, 2.5, 1.48749),  # 25
        (-11.691, 0.1, None),
        (-18.816, 1.42, 1.834),
        (-16.21, d28, None),
        (0.0, 1.22, 1.5168),
        (0.0, d30, None),  # 30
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
