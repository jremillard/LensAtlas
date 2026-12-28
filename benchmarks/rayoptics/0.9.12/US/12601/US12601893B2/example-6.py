"""US12601893B2/example-6: wide-angle lens, 8 elements, 4.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.5 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 46.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.987, 0.649, (1.544, 56)),  # 1: stop
    (6.277, 0.108, None),
    (9.287, 0.21, (1.68, 18.2)),
    (4.642, 0.152, None),
    (8.433, 0.331, (1.535, 55.7)),  # 5
    (-35.328, 0.319, None),
    (-22.288, 0.237, (1.635, 24)),
    (-561.996, 0.317, None),
    (6.172, 0.24, (1.567, 37.4)),
    (4.598, 0.294, None),  # 10
    (6.134, 0.375, (1.544, 56)),
    (-4.93, 0.31, None),
    (-4.705, 0.279, (1.65, 21.5)),
    (-3.972, 0.43, None),
    (11.61, 0.39, (1.535, 55.7)),  # 15
    (1.504, 0.25, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-2.113, 2.769e-02, 2.077e-03, -9.467e-03, -1.225e-01, 8.428e-01, -2.643e+00, 4.985e+00, -6.18e+00, 5.214e+00, -3.018e+00, 1.181e+00, -2.988e-01, 4.41e-02, -2.885e-03),
    2: (-39.075, -4.387e-02, 3.841e-01, -2.705e+00, 1.208e+01, -3.636e+01, 7.662e+01, -1.158e+02, 1.268e+02, -1.008e+02, 5.741e+01, -2.284e+01, 6.018e+00, -9.431e-01, 6.649e-02),
    3: (23.17, -6.892e-02, 4.889e-01, -3.988e+00, 2.246e+01, -8.458e+01, 2.21e+02, -4.115e+02, 5.537e+02, -5.4e+02, 3.78e+02, -1.851e+02, 6.016e+01, -1.166e+01, 1.02e+00),
    4: (12.723, 2.898e-02, -1.225e+00, 1.518e+01, -1.172e+02, 6.148e+02, -2.268e+03, 6.001e+03, -1.149e+04, 1.594e+04, -1.583e+04, 1.095e+04, -5.016e+03, 1.366e+03, -1.672e+02),
    5: (15.602, -5.634e-03, -2.106e-01, 2.447e+00, -1.873e+01, 9.985e+01, -3.764e+02, 1.014e+03, -1.965e+03, 2.734e+03, -2.702e+03, 1.848e+03, -8.307e+02, 2.206e+02, -2.619e+01),
    6: (61.916, -3.855e-02, 2.907e-01, -2.886e+00, 1.895e+01, -8.568e+01, 2.727e+02, -6.217e+02, 1.025e+03, -1.224e+03, 1.049e+03, -6.279e+02, 2.494e+02, -5.903e+01, 6.301e+00),
    7: (-24.846, -9.571e-02, 4.001e-02, 2.691e-02, -5.604e-01, -4.539e-01, 1.312e+01, -5.318e+01, 1.172e+02, -1.644e+02, 1.534e+02, -9.508e+01, 3.758e+01, -8.558e+00, 8.507e-01),
    8: (-99.0, -1.002e-01, 4.75e-02, 1.401e-01, -9.978e-01, 2.151e+00, -1.017e+00, -5.514e+00, 1.558e+01, -2.165e+01, 1.884e+01, -1.071e+01, 3.891e+00, -8.219e-01, 7.706e-02),
    9: (-37.251, -2.233e-01, 4.079e-01, -1.394e+00, 4.366e+00, -9.858e+00, 1.567e+01, -1.776e+01, 1.441e+01, -8.32e+00, 3.336e+00, -8.831e-01, 1.39e-01, -9.967e-03, 3.589e-05),
    10: (0.926, -2.798e-01, 3.47e-01, -8.371e-01, 1.785e+00, -2.772e+00, 3.109e+00, -2.558e+00, 1.567e+00, -7.242e-01, 2.524e-01, -6.477e-02, 1.151e-02, -1.255e-03, 6.262e-05),
    11: (5.503, -3.839e-02, 1.067e-01, -1.872e-01, 9.375e-02, 1e-01, -2.229e-01, 2.057e-01, -1.179e-01, 4.538e-02, -1.192e-02, 2.107e-03, -2.4e-04, 1.592e-05, -4.674e-07),
    12: (-7.297, 1.908e-02, 1.78e-01, -2.201e-01, 1.658e-02, 2.086e-01, -2.635e-01, 1.796e-01, -8.028e-02, 2.481e-02, -5.356e-03, 7.938e-04, -7.701e-05, 4.405e-06, -1.126e-07),
    13: (-1.567, 1.921e-02, 1.306e-01, -1.96e-01, 1.006e-01, 9.594e-03, -3.77e-02, 2e-02, -5.037e-03, 5.065e-04, 5.463e-05, -2.347e-05, 3.083e-06, -1.947e-07, 4.985e-09),
    14: (-7.702, 5.625e-02, 2.23e-02, -3.59e-02, -3.748e-02, 8.426e-02, -6.678e-02, 3.08e-02, -9.307e-03, 1.925e-03, -2.758e-04, 2.699e-05, -1.726e-06, 6.503e-08, -1.097e-09),
    15: (-11.315, -1.795e-01, 1.297e-01, -8.441e-02, 4.141e-02, -1.392e-02, 3.23e-03, -5.293e-04, 6.22e-05, -5.266e-06, 3.186e-07, -1.344e-08, 3.758e-10, -6.258e-12, 4.701e-14),
    16: (-5.098, -1.165e-01, 8.585e-02, -4.894e-02, 2.016e-02, -5.937e-03, 1.256e-03, -1.923e-04, 2.139e-05, -1.724e-06, 9.946e-08, -3.996e-09, 1.06e-10, -1.665e-12, 1.173e-14),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
