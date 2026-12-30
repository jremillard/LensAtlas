"""Zoom lens, 10 elements, 4.6 to 43.7 mm, f/3.49 to 5.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d12, d19, d21, d23
    1: (0.62, 14.82, 2.48, 3.43, 0.989807),
    2: (8.8, 4.36, 2.39, 8.53, 0.954704),
    3: (20.38, 1.1, 12.03, 2.98, 0.893464),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 8.279e-06, 1.099e-09, -2.208e-11, -9.045e-14, 3.623e-14),
    18: (0.0, -0.006186, -0.0008029, 1.253e-05, -7.88e-06, 0.0),
    19: (0.0, -0.003875, -0.0007285, 5.481e-05, 0.0, 0.0),
    20: (0.0, -0.001085, 6.086e-05, -6.334e-06, 0.0, 0.0),
    21: (0.0, -0.00115, 4.809e-05, -6.239e-06, 5.859e-08, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (29.388, 0.7, 1.903658),  # 1
        (18.168, 0.01, None),
        (18.168, 2.25, 1.496997),
        (31.85, 0.2, None),
        (19.24, 3.61, 1.589129),  # 5
        (-163.925, d6, None),
        (-102.448, 0.7, 1.903658),
        (5.929, 2.56, None),
        (-313.703, 0.55, 1.516798),
        (6.265, 0.01, None),  # 10
        (6.265, 1.81, 1.92286),
        (17.66, d12, None),
        (0.0, 0.5, None),
        (3.959, 3.41, 1.589129),
        (-35.162, 0.01, None),  # 15
        (-35.162, 0.5, 1.92286),
        (13.074, 0.7, None),
        (7.035, 1.0, 1.903658),
        (6.661, d19, None),
        (19.907, 1.49, 1.496997),  # 20
        (-51.994, d21, None),
        (0.0, 1.5, 1.5168),
        (0.0, d23, None),  # 23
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
