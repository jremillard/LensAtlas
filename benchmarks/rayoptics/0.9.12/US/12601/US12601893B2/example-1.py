"""US12601893B2/example-1: wide-angle lens, 8 elements, 4.53 mm. RayOptics 0.9.12.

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
HALF_FIELD = 47.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.982, 0.65, (1.544, 56)),  # 1: stop
    (6.307, 0.095, None),
    (11.141, 0.21, (1.68, 18.2)),
    (5.311, 0.139, None),
    (7.974, 0.317, (1.535, 55.7)),  # 5
    (-100.413, 0.3, None),
    (56.69, 0.219, (1.68, 18.2)),
    (22.501, 0.167, None),
    (-4.29, 0.34, (1.535, 55.7)),
    (-3.77, 0.137, None),  # 10
    (7.407, 0.21, (1.614, 25.9)),
    (3.577, 0.209, None),
    (6.279, 0.378, (1.567, 37.4)),
    (-3.38, 0.789, None),
    (27.47, 0.35, (1.535, 55.7)),  # 15
    (1.631, 0.18, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.7, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-2.224, 9.129e-03, 1.988e-01, -1.165e+00, 4.31e+00, -1.086e+01, 1.926e+01, -2.456e+01, 2.276e+01, -1.532e+01, 7.399e+00, -2.498e+00, 5.591e-01, -7.447e-02, 4.468e-03),
    2: (-54.519, -2.512e-02, 1.612e-01, -1.233e+00, 5.871e+00, -1.858e+01, 4.085e+01, -6.417e+01, 7.292e+01, -6.004e+01, 3.544e+01, -1.461e+01, 3.991e+00, -6.489e-01, 4.751e-02),
    3: (31.908, -3.988e-02, -7.842e-02, 1.457e+00, -9.29e+00, 3.765e+01, -1.039e+02, 2.012e+02, -2.773e+02, 2.733e+02, -1.909e+02, 9.219e+01, -2.924e+01, 5.475e+00, -4.582e-01),
    4: (13.587, -3.782e-02, 2.773e-01, -2.839e+00, 1.863e+01, -7.42e+01, 1.866e+02, -2.963e+02, 2.721e+02, -7.592e+01, -1.333e+02, 1.876e+02, -1.126e+02, 3.456e+01, -4.418e+00),
    5: (1.116, -1.044e-02, -1.957e-02, -1.106e-01, 4.373e+00, -4.047e+01, 2.04e+02, -6.529e+02, 1.408e+03, -2.099e+03, 2.17e+03, -1.528e+03, 6.995e+02, -1.878e+02, 2.245e+01),
    6: (-73.834, -8.318e-03, -1.487e-01, 1.116e+00, -4.808e+00, 1.192e+01, -1.612e+01, 9.569e+00, -3.987e+00, 2.389e+01, -6.011e+01, 7.084e+01, -4.542e+01, 1.545e+01, -2.2e+00),
    7: (87.994, -1.079e-01, 3.544e-01, -3.178e+00, 1.601e+01, -5.211e+01, 1.105e+02, -1.44e+02, 8.302e+01, 6.405e+01, -1.802e+02, 1.756e+02, -9.41e+01, 2.748e+01, -3.435e+00),
    8: (-30.333, -2.655e-02, -4.507e-01, 3.511e+00, -1.89e+01, 6.831e+01, -1.711e+02, 3.04e+02, -3.89e+02, 3.595e+02, -2.378e+02, 1.096e+02, -3.347e+01, 6.076e+00, -4.96e-01),
    9: (3.009, 4.11e-02, -2.21e-01, 1.175e+00, -5.655e+00, 1.865e+01, -4.154e+01, 6.455e+01, -7.165e+01, 5.734e+01, -3.287e+01, 1.318e+01, -3.504e+00, 5.547e-01, -3.953e-02),
    10: (0.639, -2.595e-03, 1.328e-01, -2.976e-01, -9.807e-01, 5.512e+00, -1.223e+01, 1.657e+01, -1.517e+01, 9.728e+00, -4.386e+00, 1.365e+00, -2.797e-01, 3.39e-02, -1.843e-03),
    11: (-14.303, -1.762e-01, 3.095e-01, -1.421e-01, -1.488e+00, 5.036e+00, -8.795e+00, 9.974e+00, -7.828e+00, 4.336e+00, -1.691e+00, 4.541e-01, -7.982e-02, 8.259e-03, -3.81e-04),
    12: (-0.896, -1.982e-01, 4.53e-02, 3.507e-01, -1.182e+00, 2.119e+00, -2.529e+00, 2.124e+00, -1.275e+00, 5.472e-01, -1.66e-01, 3.468e-02, -4.734e-03, 3.798e-04, -1.357e-05),
    13: (5.299, 1.248e-01, -4.244e-01, 8.02e-01, -1.113e+00, 1.164e+00, -9.297e-01, 5.598e-01, -2.499e-01, 8.136e-02, -1.892e-02, 3.048e-03, -3.222e-04, 2.007e-05, -5.582e-07),
    14: (-18.381, 1.113e-01, -1.313e-01, 1.107e-01, -3.772e-03, -9.829e-02, 1.096e-01, -6.517e-02, 2.504e-02, -6.577e-03, 1.196e-03, -1.484e-04, 1.2e-05, -5.703e-07, 1.209e-08),
    15: (-0.183, -2.111e-01, 7.959e-02, 5.821e-03, -2.221e-02, 1.269e-02, -4.146e-03, 8.935e-04, -1.334e-04, 1.404e-05, -1.041e-06, 5.334e-08, -1.797e-09, 3.583e-11, -3.206e-13),
    16: (-5.534, -1.425e-01, 8.384e-02, -3.283e-02, 8.306e-03, -1.182e-03, 2.096e-05, 2.641e-05, -5.408e-06, 5.332e-07, -2.742e-08, 4.357e-10, 2.654e-11, -1.475e-12, 2.245e-14),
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
