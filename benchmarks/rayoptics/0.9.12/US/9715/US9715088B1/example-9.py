"""Wide-angle lens, 6 elements, 3.16 mm, f/2.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.51327, -0.0033043, -0.0010482, 7.6135e-05, -2.0813e-06, 0.0, 0.0, 0.0),
    2: (-0.65808, 0.0039373, -0.0018097, -0.00033951, 0.00019819, -3.1044e-05, 0.0, 0.0),
    3: (-80.865, -0.018012, 0.0022715, -0.0013105, 0.00028849, -1.4062e-05, 0.0, 0.0),
    4: (-7.3659, -0.014348, 0.0054299, -0.001366, 0.00040792, 9.0843e-05, 0.0, 0.0),
    6: (0.082795, -0.0049603, 0.003979, -0.0056149, 0.0029776, -0.0009173, 0.0, 0.0),
    7: (-0.23205, 0.024401, -0.024728, 0.013341, -0.0042796, 0.00047483, 0.0, 0.0),
    8: (80.49, -0.071756, 0.045101, -0.036619, 0.019121, -0.0057209, 0.00078196, -2.1293e-18),
    9: (-12.05, 0.0023918, 0.010992, -0.0065148, 0.0022433, -0.00043328, 4.4802e-05, 0.0),
    10: (-62.075, -0.0096219, 0.004184, -0.0018877, 0.0010844, -0.0002708, 1.6499e-05, 0.0),
    11: (5.1661, -0.00787, -0.0017179, 0.0027855, -0.0015035, 0.00050653, -5.9141e-05, 0.0),
    12: (0.068595, -0.014925, -0.0029748, 0.0024978, -0.00078989, 0.00015137, -1.4345e-05, 5.1916e-07),
    13: (-58.959, 0.0077724, -0.0094586, 0.0027429, -0.00053504, 6.6059e-05, -4.4728e-06, 1.2889e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.826, 0.831, 1.589),  # 1
    (1.416, 2.364, None),
    (-10.532, 2.085, 1.535),
    (-4.485, 0.174, None),
    (0.0, -0.031, None),  # 5
    (3.161, 1.541, 1.535),
    (-2.341, 0.1, None),
    (-19.491, 0.373, 1.639),
    (2.351, 0.312, None),
    (6.903, 0.749, 1.544),  # 10
    (-6.271, 2.024, None),
    (-3.797, 0.408, 1.544),
    (-16.329, 0.3, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.179, None),  # 15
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
