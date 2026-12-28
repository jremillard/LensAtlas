"""US12736776B2/example-4: wide-angle lens, 8 elements, 4.53 mm. RayOptics 0.9.12.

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
EPD = 4.53 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 46.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.962, 0.677, (1.497, 81.6)),  # 1: stop
    (5.762, 0.127, None),
    (7.49, 0.22, (1.68, 18.2)),
    (4.686, 0.119, None),
    (6.535, 0.305, (1.535, 55.7)),  # 5
    (38.664, 0.343, None),
    (-44.486, 0.231, (1.65, 21.5)),
    (165.058, 0.309, None),
    (5.738, 0.272, (1.567, 37.4)),
    (4.132, 0.261, None),  # 10
    (6.113, 0.389, (1.544, 56)),
    (-4.468, 0.15, None),
    (-5.843, 0.224, (1.635, 24)),
    (-5.755, 0.846, None),
    (26.343, 0.264, (1.535, 55.7)),  # 15
    (1.659, 0.25, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-1.979, 3.189e-02, -5.293e-02, 3.021e-01, -1.21e+00, 3.313e+00, -6.399e+00, 8.829e+00, -8.759e+00, 6.24e+00, -3.155e+00, 1.103e+00, -2.532e-01, 3.429e-02, -2.075e-03),
    2: (-25.768, -2.647e-02, 2.272e-01, -1.453e+00, 5.86e+00, -1.61e+01, 3.12e+01, -4.351e+01, 4.411e+01, -3.247e+01, 1.715e+01, -6.315e+00, 1.537e+00, -2.22e-01, 1.437e-02),
    3: (20.34, -4.59e-02, 2.409e-01, -1.485e+00, 6.593e+00, -1.995e+01, 4.271e+01, -6.735e+01, 8.114e+01, -7.649e+01, 5.628e+01, -3.112e+01, 1.199e+01, -2.826e+00, 3.028e-01),
    4: (12.286, 3.965e-02, -1.493e+00, 1.891e+01, -1.513e+02, 8.224e+02, -3.133e+03, 8.529e+03, -1.675e+04, 2.375e+04, -2.405e+04, 1.694e+04, -7.886e+03, 2.179e+03, -2.705e+02),
    5: (6.67, -1.879e-02, -1.467e-01, 1.982e+00, -1.581e+01, 8.303e+01, -2.976e+02, 7.471e+02, -1.333e+03, 1.698e+03, -1.529e+03, 9.503e+02, -3.867e+02, 9.259e+01, -9.859e+00),
    6: (0.0, -3.46e-02, 2.868e-01, -3.44e+00, 2.674e+01, -1.393e+02, 4.995e+02, -1.257e+03, 2.252e+03, -2.882e+03, 2.614e+03, -1.64e+03, 6.773e+02, -1.654e+02, 1.812e+01),
    7: (-74.25, -7.77e-02, -1.271e-01, 1.509e+00, -9.125e+00, 3.343e+01, -8.08e+01, 1.308e+02, -1.374e+02, 8.145e+01, -6.999e+00, -2.92e+01, 2.341e+01, -8.039e+00, 1.097e+00),
    8: (99.0, -8.966e-02, -7.989e-02, 1.169e+00, -6.097e+00, 1.924e+01, -4.123e+01, 6.233e+01, -6.73e+01, 5.177e+01, -2.785e+01, 1.006e+01, -2.253e+00, 2.635e-01, -9.655e-03),
    9: (-34.964, -2.066e-01, 3.435e-01, -1.096e+00, 3.269e+00, -6.939e+00, 1.016e+01, -1.031e+01, 7.15e+00, -3.218e+00, 7.887e-01, -6.554e-03, -5.732e-02, 1.556e-02, -1.412e-03),
    10: (-2.742, -2.558e-01, 3.908e-01, -1.396e+00, 4.017e+00, -8.153e+00, 1.18e+01, -1.234e+01, 9.37e+00, -5.151e+00, 2.024e+00, -5.532e-01, 9.966e-02, -1.063e-02, 5.074e-04),
    11: (5.475, -2.416e-02, 1.424e-01, -4.622e-01, 7.902e-01, -9.54e-01, 8.541e-01, -5.641e-01, 2.714e-01, -9.403e-02, 2.313e-02, -3.93e-03, 4.379e-04, -2.877e-05, 8.438e-07),
    12: (-10.384, 1.731e-02, 2.85e-01, -6.718e-01, 8.805e-01, -7.909e-01, 5.176e-01, -2.527e-01, 9.232e-02, -2.503e-02, 4.94e-03, -6.877e-04, 6.383e-05, -3.54e-06, 8.859e-08),
    13: (-0.097, 4.373e-02, 1.785e-01, -5.371e-01, 7.4e-01, -6.222e-01, 3.476e-01, -1.349e-01, 3.714e-02, -7.236e-03, 9.734e-04, -8.502e-05, 4.169e-06, -6.671e-08, -1.628e-09),
    14: (-14.269, 6.137e-02, 5.274e-02, -2.244e-01, 3.044e-01, -2.388e-01, 1.214e-01, -4.222e-02, 1.034e-02, -1.804e-03, 2.227e-04, -1.9e-05, 1.064e-06, -3.507e-08, 5.142e-10),
    15: (-7.792, -2.345e-01, 2.065e-01, -1.52e-01, 7.97e-02, -2.838e-02, 7.008e-03, -1.23e-03, 1.559e-04, -1.433e-05, 9.463e-07, -4.383e-08, 1.352e-09, -2.495e-11, 2.086e-13),
    16: (-5.825, -1.547e-01, 1.477e-01, -1.029e-01, 5.003e-02, -1.717e-02, 4.208e-03, -7.445e-04, 9.557e-05, -8.883e-06, 5.909e-07, -2.739e-08, 8.396e-10, -1.53e-11, 1.253e-13),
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
