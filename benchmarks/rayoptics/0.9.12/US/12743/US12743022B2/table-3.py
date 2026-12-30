"""Lithography lens for the i-line, 1:1, large field, design N342a. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.5  # nm
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 56.96  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.879678e-07, -3.856109e-11, -9.892283e-16, 5.011228e-19, -5.478951e-23, 2.692253e-27),
    2: (0.0, 2.680864e-07, -3.43217e-11, 5.170746e-16, 1.752725e-19, -1.610997e-23, 5.340503e-28),
    10: (0.0, 1.554667e-07, 6.188552e-14, 5.909591e-16, -3.913635e-19, 8.348405e-23, -1.142445e-26),
    13: (0.0, 1.332664e-07, 1.528943e-12, -2.362353e-16, 4.583681e-20, -8.184644e-24, 6.33055e-28),
    33: (0.0, -1.332664e-07, -1.528943e-12, 2.362353e-16, -4.583681e-20, 8.184644e-24, -6.33055e-28),
    36: (0.0, -1.554667e-07, -6.188552e-14, -5.909591e-16, 3.913635e-19, -8.348405e-23, 1.142445e-26),
    44: (0.0, -2.680864e-07, 3.43217e-11, -5.170746e-16, -1.752725e-19, 1.610997e-23, -5.340503e-28),
    45: (0.0, -3.879678e-07, 3.856109e-11, 9.892283e-16, -5.011228e-19, 5.478951e-23, -2.692253e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-152.507, 19.482, 1.474477),  # 1
    (-299.336, 1.0, None),
    (330.75, 46.756, 1.474477),
    (-266.521, 36.322, None),
    (205.579, 26.444, 1.619068),  # 5
    (1122.671, 67.004, None),
    (-486.776, 6.997, 1.474477),
    (227.711, 11.969, None),
    (1387.683, 18.089, 1.474477),
    (-170.878, 15.194, None),  # 10
    (-105.571, 6.999, 1.474477),
    (188.53, 33.004, None),
    (-682.872, 20.113, 1.474477),
    (-178.054, 28.329, None),
    (-97.114, 6.998, 1.619068),  # 15
    (4591.627, 6.761, None),
    (-1604.813, 31.793, 1.474477),
    (-148.65, 0.993, None),
    (-963.024, 27.129, 1.474477),
    (-188.861, 0.998, None),  # 20
    (2122.29, 27.687, 1.474477),
    (-252.641, 2.991, None),
    (0.0, 2.991, None),
    (252.641, 27.687, 1.474477),
    (-2122.29, 0.998, None),  # 25
    (188.861, 27.129, 1.474477),
    (963.024, 0.993, None),
    (148.65, 31.793, 1.474477),
    (1604.813, 6.761, None),
    (-4591.627, 6.998, 1.619068),  # 30
    (97.114, 28.329, None),
    (178.054, 20.113, 1.474477),
    (682.872, 33.004, None),
    (-188.53, 6.999, 1.474477),
    (105.571, 15.194, None),  # 35
    (170.878, 18.089, 1.474477),
    (-1387.683, 11.969, None),
    (-227.711, 6.997, 1.474477),
    (486.776, 67.004, None),
    (-1122.671, 26.444, 1.619068),  # 40
    (-205.579, 36.322, None),
    (266.521, 46.756, 1.474477),
    (-330.75, 1.0, None),
    (299.336, 19.482, 1.474477),
    (152.507, 56.96, None),  # 45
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
