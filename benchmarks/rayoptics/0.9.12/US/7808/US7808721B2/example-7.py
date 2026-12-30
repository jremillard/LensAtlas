"""Zoom lens, 7 elements, 8.1 to 23.32 mm, f/1.86 to 3.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.41  # no value depends on it

POSITIONS = {  # d2, d8, d12, d14
    1: (20.69, 3.59, 1.26, 3.39),
    2: (9.75, 6.22, 5.55, 1.39),
    3: (6.43, 17.41, 4.68, 0.04),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.518, 4.88141e-05, -3.21382e-08, 0.0, 4.02767e-12),
    2: (-2.161, 6.44536e-05, -2.46896e-07, 7.75334e-09, 0.0),
    3: (-0.175, -1.92171e-05, -3.8973e-07, -1.82966e-08, 1.26317e-10),
    4: (-17.775, -1.94577e-05, -2.58431e-07, -1.15784e-08, 1.32488e-10),
    5: (0.036, -2.54431e-05, -5.5873e-07, -5.36386e-10, -6.90965e-12),
    11: (-11.838, -0.000137364, -4.56316e-06, -3.54608e-08, 0.0),
    12: (-0.837, -5.64622e-05, -6.19494e-06, 3.58402e-08, -1.10103e-09),
    13: (-2.908, -0.000986766, 3.81895e-05, 0.0, 0.0),
    14: (0.0, 0.0, 3.39609e-05, 5.27968e-08, 0.0),
}  # fmt: skip


def rows(d2, d8, d12, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-22.274, 0.9, 1.43875),  # 1
        (15.613, d2, None),
        (14.914, 2.05, 1.7432),
        (-36.211, 0.1, None),
        (6.74, 2.89, 1.883),  # 5
        (30.586, 0.5, 2.00069),
        (4.878, 1.72, None),
        (0.0, d8, None),
        (-8.33, 0.8, 1.94595),
        (-14.723, 0.18, None),  # 10
        (60.339, 2.55, 1.883),
        (-11.469, d12, None),
        (-11.106, 1.0, 1.52542),
        (-7.881, d14, None),
        (0.0, 0.74, 1.54771),  # 15
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.4, None),  # 18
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
