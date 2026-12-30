"""Zoom lens, 7 elements, 4.8 to 13.429 mm, f/2.895 to 5.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.24  # no value depends on it

POSITIONS = {  # d5, d9, d14
    1: (1.1, 8.74, 2.3),
    2: (2.96, 3.133, 6.047),
    3: (1.096, 1.395, 9.649),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (27.14798, 0.000124839, -7.767869e-07, 4.496668e-09, 4.070339e-11, 0.0, 0.0, 0.0),
    6: (-26.61163, -0.001129382, -0.0001096657, -6.526982e-07, 8.896087e-07, 6.390252e-08, -4.842119e-09, 0.0),
    7: (86.33918, -0.002319369, -8.553969e-05, 7.114406e-06, 1.484657e-06, 0.0, 0.0, 0.0),
    11: (-0.7647182, 0.001669716, -1.685006e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-2.390824, -0.0001466771, 7.441145e-06, -3.835669e-06, -4.478852e-06, 0.0, 0.0, 0.0),
    14: (0.8981109, 0.002403249, 0.0004322386, -3.835845e-05, 8.110285e-06, 8.081794e-06, 5.119148e-07, -1.305499e-06),
    15: (-193.9775, -0.001544973, 0.0004456419, 0.0, 0.0, 0.0, 0.0, 0.0),
    16: (-97.44186, -0.002345827, 0.0004366303, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d9, d14):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (70.28, 1.8, 1.618),  # 1
        (-54.867, 0.8, 1.51823),
        (12.045, 1.7, None),
        (0.0, 7.5, 1.713),
        (0.0, d5, None),  # 5
        (17.861, 1.15, 1.585),
        (-27.662, 0.46, None),
        (-5.367, 0.58, 1.48749),
        (13.458, d9, None),
        (0.0, 0.13, None),  # 10
        (2.989, 1.84, 1.497),
        (-11.293, 0.06, None),
        (6.53, 0.6, 1.6142),
        (3.251, d14, None),
        (-15.302, 0.8, 1.585),  # 15
        (-12.077, 0.37, None),
        (0.0, 0.368, 1.51633),
        (0.0, 5.1818, None),  # 18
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
