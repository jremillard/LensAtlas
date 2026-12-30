"""Zoom lens, 12 elements, 6.44 to 48.95 mm, f/3.49 to 5.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d12, d17, d22, d25
    1: (0.6, 10.95, 14.74, 3.85, 10.73),
    2: (7.4, 4.15, 8.4, 11.11, 9.74),
    3: (11.05, 0.5, 0.5, 25.76, 3.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 3.34641e-05, -4.99969e-08, -9.13795e-10, 9.37222e-12),
    10: (0.0, -0.000446866, -4.68857e-06, 2.24254e-07, -7.22176e-09),
    18: (0.0, -0.000134378, 2.28435e-06, -1.69311e-07, 4.13129e-09),
    19: (0.0, 0.000101953, 2.74039e-06, -2.06015e-07, 5.14314e-09),
    25: (0.0, 0.00010297, 6.54683e-08, 3.82816e-08, -3.22546e-09),
}  # fmt: skip


def rows(d8, d12, d17, d22, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (-149.275, 1.2, 1.92286),  # 1
        (27.013, 1.56, None),
        (0.0, 15.4, 1.801),
        (0.0, 0.2, None),
        (71.283, 1.87, 1.6968),  # 5
        (-106.683, 0.2, None),
        (18.326, 3.41, 1.6935),
        (-63.16, d8, None),
        (-36.828, 0.9, 1.8061),
        (7.439, 1.21, None),  # 10
        (25.261, 1.29, 1.84666),
        (62.543, d12, None),
        (21.357, 2.07, 1.92286),
        (-49.304, 0.5, None),
        (0.0, 1.12, None),  # 15
        (-20.134, 0.62, 1.8061),
        (37.635, d17, None),
        (10.943, 4.02, 1.497),
        (-15.182, 0.2, None),
        (25.759, 3.39, 1.6968),  # 20
        (-12.45, 0.7, 1.801),
        (17.026, d22, None),
        (262.044, 0.65, 1.801),
        (7.7, 4.33, 1.58913),
        (-15.657, d25, None),  # 25
        (0.0, 0.75, 1.51633),
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 29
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
