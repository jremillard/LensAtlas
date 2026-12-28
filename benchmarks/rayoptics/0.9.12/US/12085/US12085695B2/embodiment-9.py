"""US12085695B2/embodiment-9: miniature camera lens, 10 elements, 8.68 mm, f/1.95. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 8.68 / 1.95
HALF_FIELD = 43.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.814, None),  # 1: stop
    (3.2072, 0.941, (1.545, 56.1)),
    (4.1791, 0.051, None),
    (4.1036, 0.451, (1.544, 56)),
    (7.9457, 0.291, None),  # 5
    (12.7389, 0.32, (1.686, 18.4)),
    (8.6969, 0.284, None),
    (105.4075, 0.671, (1.544, 56)),
    (-9.0949, 0.156, None),
    (-7.0594, 0.39, (1.686, 18.4)),  # 10
    (-10.5391, 0.081, None),
    (-23.4019, 0.38, (1.686, 18.4)),
    (-39.8314, 0.755, None),
    (14.5543, 0.433, (1.686, 18.4)),
    (13.1742, -0.647, None),  # 15
    (0.0, 1.2, None),
    (4.9654, 0.52, (1.534, 56)),
    (3.9075, 0.145, None),
    (3.579, 0.64, (1.587, 28.3)),
    (5.4362, 1.137, None),  # 20
    (-13.7089, 0.7, (1.587, 28.3)),
    (6.6346, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.2791, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (-0.735408, 2.371355e-03, 6.887361e-04, -4.005963e-04, 1.819312e-04, -4.863737e-05, 6.621663e-06, -4.41973e-07, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-24.084, 1.772572e-02, -1.306175e-02, 4.830899e-03, -1.64049e-03, 4.37925e-04, -6.523882e-05, 3.804841e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-26.2985, 2.210491e-02, -1.726245e-02, 8.294917e-03, -3.094346e-03, 8.031804e-04, -1.102514e-04, 5.850413e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-1.95997, -6.51108e-03, 4.012493e-03, -1.786732e-03, 1.175988e-03, -5.3275e-04, 1.29646e-04, -1.213956e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (9.68, -1.699197e-02, 3.604856e-04, 3.636494e-03, -2.528503e-03, 8.000675e-04, -1.156603e-04, 6.173889e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-8.27251, -1.086383e-02, -1.427625e-04, 2.432157e-03, -1.53468e-03, 3.784436e-04, -2.183637e-05, -2.236091e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-99.0, -1.047786e-03, -4.753338e-03, 3.3802e-03, -2.187479e-03, 8.913116e-04, -2.687114e-04, 5.523173e-05, -5.177363e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (11.206, 7.229242e-03, -1.790472e-02, 1.240139e-02, -4.27174e-03, 5.270355e-04, 5.675255e-05, -1.673319e-05, -1.759901e-07, 1.632983e-07, 0.0, 0.0, 0.0, 0.0),
    10: (5.87061, 1.277392e-02, -1.581959e-02, -5.94623e-03, 2.432498e-02, -2.338511e-02, 1.270652e-02, -4.331139e-03, 8.393761e-04, -2.571049e-05, -3.22838e-05, 8.695305e-06, -9.96316e-07, 4.508214e-08),
    11: (15.1839, 1.604554e-02, -1.043488e-02, -3.956712e-03, 5.811266e-03, 8.342872e-04, -3.872489e-03, 2.612718e-03, -9.538771e-04, 2.198464e-04, -3.304004e-05, 3.154911e-06, -1.741795e-07, 4.23886e-09),
    12: (82.834, -8.806011e-03, 1.539587e-02, -2.662932e-02, 2.140855e-02, -9.704777e-03, 2.603245e-03, -4.082078e-04, 3.46134e-05, -1.229914e-06, 0.0, 0.0, 0.0, 0.0),
    13: (79.6179, -1.737601e-02, 1.165114e-02, -1.047277e-02, 5.774712e-03, -2.01182e-03, 4.412155e-04, -5.826384e-05, 4.215189e-06, -1.282036e-07, 0.0, 0.0, 0.0, 0.0),
    14: (9.0865, -1.748857e-02, 5.845884e-03, -1.241165e-03, -6.054779e-04, 4.531537e-04, -1.379529e-04, 2.376987e-05, -2.404256e-06, 1.334876e-07, -3.136913e-09, 0.0, 0.0, 0.0),
    15: (7.47519, -2.567863e-02, 9.049762e-03, -2.611505e-03, 2.41021e-04, 7.67298e-05, -3.115099e-05, 5.0452e-06, -4.326679e-07, 1.921804e-08, -3.484711e-10, 0.0, 0.0, 0.0),
    17: (-4.01053, -1.011876e-02, -1.087837e-04, -1.807668e-04, -1.451401e-05, 2.575215e-05, -6.831088e-06, 9.291987e-07, -7.36912e-08, 3.391974e-09, -8.228421e-11, 7.831246e-13, 0.0, 0.0),
    18: (-5.37328, -1.001032e-02, 5.16563e-03, -2.855055e-03, 8.486843e-04, -1.599776e-04, 2.014709e-05, -1.712414e-06, 9.676293e-08, -3.475908e-09, 7.169605e-11, -6.453813e-13, 0.0, 0.0),
    19: (-1.77145, -3.363416e-02, 8.200254e-03, -2.072926e-03, 4.300541e-04, -6.596225e-05, 7.009224e-06, -5.052812e-07, 2.454896e-08, -7.914062e-10, 1.623584e-11, -1.92037e-13, 9.977034e-16, 0.0),
    20: (-1.01355, -2.278383e-02, 2.702131e-03, -2.2296e-04, 1.959555e-05, -1.813954e-06, 1.075492e-08, 2.156525e-08, -2.674884e-09, 1.644062e-10, -5.975152e-12, 1.306743e-13, -1.597342e-15, 8.41511e-18),
    21: (0.549832, -3.897883e-02, 1.108623e-02, -2.314549e-03, 3.740882e-04, -4.361776e-05, 3.586254e-06, -2.082537e-07, 8.564442e-09, -2.479204e-10, 4.943371e-12, -6.469146e-14, 5.006864e-16, -1.738812e-18),
    22: (-1.18589, -4.064053e-02, 1.018475e-02, -1.870089e-03, 2.463026e-04, -2.342338e-05, 1.618973e-06, -8.152285e-08, 2.979722e-09, -7.807828e-11, 1.428552e-12, -1.733471e-14, 1.254463e-16, -4.101522e-19),
}  # fmt: skip

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 14,
    8: 17,
    9: 19,
    10: 21,
}  # number: front surface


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
