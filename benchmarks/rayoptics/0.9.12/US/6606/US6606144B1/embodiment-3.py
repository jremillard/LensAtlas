"""Lithography lens for 193 nm, 1:4, NA 0.75, with six aspheres. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27
EPD = 1.0  # no value depends on it
DISTANCE = 55.000001  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 9.61814e-08, -3.78122e-12, 3.92716e-17, 4.24498e-21, -2.20614e-24, 2.00305e-28),
    4: (0.0, 2.63695e-08, -8.82693e-13, 2.90428e-17, 2.8545e-22, -1.70241e-25, 9.2923e-30),
    13: (0.0, -8.89053e-09, -2.24185e-13, -2.11101e-18, -1.08571e-23, 4.70441e-28, 1.30782e-32),
    20: (0.0, 4.08033e-08, -5.8285e-12, 1.32297e-16, 1.17896e-20, -9.74397e-25, 5.78268e-29),
    29: (0.0, 1.86307e-08, -1.46992e-14, -4.48096e-18, -1.80733e-23, 9.86636e-28, -1.18893e-32),
    39: (0.0, -2.56013e-08, -5.17336e-12, 7.40082e-17, -1.06082e-20, 5.06294e-24, -3.12361e-28),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7091.42905, 15.0, 1.560326),  # 1
    (355.28402, 26.433708, None),
    (-130.38826, 25.91881, 1.560326),
    (-754.549, 17.524438, None),
    (-184.75652, 50.0, 1.560326),  # 5
    (-201.31203, 1.0, None),
    (-19890.02238, 49.483069, 1.560326),
    (-316.51565, 1.0, None),
    (1245.95085, 42.403865, 1.560326),
    (-498.42771, 66.560407, None),  # 10
    (278.47126, 51.637906, 1.560326),
    (-5012.84861, 1.0, None),
    (289.66134, 44.179422, 1.560326),
    (-2001.37857, 42.267253, None),
    (790.93523, 49.069868, 1.560326),  # 15
    (135.96684, 33.309217, None),
    (-267.8784, 17.040059, 1.560326),
    (270.92888, 19.267729, None),
    (-142.62085, 16.121708, 1.560326),
    (178.57511, 16.822454, None),  # 20
    (-421.32209, 50.0, 1.560326),
    (-259.46576, 1.0, None),
    (-2487.25765, 50.0, 1.560326),
    (-308.14629, 76.76852, None),
    (280.0, 41.127434, 1.560326),  # 25
    (-720.48955, 1.0, None),
    (0.0, 42.733304, None),
    (-291.63339, 24.106015, 1.560326),
    (462.50054, 3.91527, None),
    (471.58425, 40.504164, 1.560326),  # 30
    (-415.23032, 1.0, None),
    (454.04392, 43.243602, 1.560326),
    (-454.04392, 16.312093, None),
    (165.07875, 34.495142, 1.560326),
    (339.14804, 1.0, None),  # 35
    (150.0, 50.0, 1.560326),
    (224.50669, 1.70639, None),
    (129.56425, 36.373254, 1.560326),
    (270.95319, 6.298515, None),
    (-21804.34155, 50.0, 1.560326),  # 40
    (0.0, 11.000007, None),  # 41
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
out["image"] = focus(lens)
print(json.dumps(out))
