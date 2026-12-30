"""Zoom lens, 13 elements, 6.5 to 30.6 mm, f/3.74 to 5.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.33  # no value depends on it

POSITIONS = {  # d8, d13, d19, d22, d27
    1: (1.0357, 11.4002, 6.6537, 3.8073, 1.000306),
    2: (6.6328, 5.803, 2.6818, 7.7792, 1.00059),
    3: (10.9658, 1.47, 4.2525, 6.2085, 1.000887),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-8.6507, 4.888e-05, -5.4852e-07, 0.0),
    10: (5.8403, -0.0013781, -7.9843e-06, -9.5237e-06),
    16: (-12.6168, -0.00013988, 1.777e-06, 0.0),
    22: (-11.1342, -0.00017154, -6.0696e-07, 0.0),
}  # fmt: skip


def rows(d8, d13, d19, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (50.0, 1.0, 1.84666),  # 1
        (10.9, 2.1, None),
        (0.0, 10.5, 1.804),
        (0.0, 0.2, None),
        (18.955, 2.6, 1.49782),  # 5
        (-16.8287, 0.1, None),
        (24.7775, 1.8, 1.7433),
        (-616.4597, d8, None),
        (-20.9803, 0.9, 1.8208),
        (8.7929, 1.0, None),  # 10
        (-10.4372, 0.9, 1.816),
        (7.3865, 1.8, 1.84666),
        (-27.8034, d13, None),
        (0.0, 0.2, None),
        (10.5499, 2.2, 1.589129),  # 15
        (-18.3608, 0.3, None),
        (8.7286, 3.4, 1.49782),
        (-9.0124, 0.9, 1.785896),
        (8.5239, d19, None),
        (9.3388, 0.9, 1.785896),  # 20
        (5.7878, 2.6, 1.49782),
        (-16.8053, d22, None),
        (72.238, 2.3, 1.51633),
        (-7.1765, 0.9, 1.755199),
        (227.3969, 4.39, None),  # 25
        (0.0, 1.65, 1.54437),
        (0.0, d27, None),  # 27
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
