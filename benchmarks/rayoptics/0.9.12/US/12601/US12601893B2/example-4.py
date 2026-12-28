"""US12601893B2/example-4: wide-angle lens, 8 elements, 4.56 mm. RayOptics 0.9.12.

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
EPD = 4.56 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 47.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.039, 0.628, (1.544, 56)),  # 1: stop
    (6.432, 0.109, None),
    (10.647, 0.21, (1.68, 18.2)),
    (5.084, 0.093, None),
    (5.781, 0.338, (1.535, 55.7)),  # 5
    (33.327, 0.321, None),
    (49.315, 0.216, (1.68, 18.2)),
    (57.123, 0.144, None),
    (-5.135, 0.265, (1.535, 55.7)),
    (-5.737, 0.206, None),  # 10
    (4.972, 0.28, (1.614, 25.9)),
    (3.244, 0.197, None),
    (6.359, 0.46, (1.544, 56)),
    (-2.932, 0.573, None),
    (21.224, 0.4, (1.535, 55.7)),  # 15
    (1.461, 0.2, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.75, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-2.778, 1.048e-02, 1.711e-01, -9.772e-01, 3.497e+00, -8.571e+00, 1.478e+01, -1.829e+01, 1.641e+01, -1.066e+01, 4.964e+00, -1.613e+00, 3.47e-01, -4.44e-02, 2.557e-03),
    2: (-61.973, -3.203e-02, 2.779e-01, -1.91e+00, 8.017e+00, -2.271e+01, 4.533e+01, -6.52e+01, 6.832e+01, -5.214e+01, 2.865e+01, -1.103e+01, 2.821e+00, -4.302e-01, 2.95e-02),
    3: (34.975, -5.395e-02, 3.788e-01, -2.804e+00, 1.397e+01, -4.603e+01, 1.046e+02, -1.691e+02, 1.975e+02, -1.678e+02, 1.028e+02, -4.439e+01, 1.284e+01, -2.237e+00, 1.778e-01),
    4: (12.319, -4.477e-02, 6.594e-01, -8.522e+00, 6.367e+01, -2.997e+02, 9.526e+02, -2.129e+03, 3.413e+03, -3.951e+03, 3.275e+03, -1.896e+03, 7.279e+02, -1.665e+02, 1.716e+01),
    5: (4.169, -1.686e-02, -8.453e-03, -1.659e-03, 2.123e+00, -2.133e+01, 1.077e+02, -3.365e+02, 6.991e+02, -9.959e+02, 9.781e+02, -6.518e+02, 2.815e+02, -7.115e+01, 7.989e+00),
    6: (58.449, -2.151e-02, 4.486e-02, -6.939e-01, 7.317e+00, -4.588e+01, 1.813e+02, -4.789e+02, 8.753e+02, -1.124e+03, 1.012e+03, -6.26e+02, 2.531e+02, -6.026e+01, 6.402e+00),
    7: (99.0, -1.569e-01, 9.759e-01, -7.347e+00, 3.445e+01, -1.08e+02, 2.27e+02, -3.094e+02, 2.355e+02, -1.468e+01, -1.742e+02, 1.957e+02, -1.074e+02, 3.11e+01, -3.81e+00),
    8: (99.0, -1.015e-01, 4.276e-01, -1.93e+00, 3.805e+00, 1.163e-01, -2.117e+01, 6.139e+01, -9.919e+01, 1.051e+02, -7.588e+01, 3.706e+01, -1.173e+01, 2.172e+00, -1.784e-01),
    9: (4.135, 3.703e-02, -1.114e-01, 1.668e+00, -1.137e+01, 4.041e+01, -9.03e+01, 1.376e+02, -1.481e+02, 1.143e+02, -6.3e+01, 2.423e+01, -6.186e+00, 9.422e-01, -6.479e-02),
    10: (3.168, -9.517e-03, 1.622e-01, -4.438e-01, -2.716e-01, 3.192e+00, -7.34e+00, 9.676e+00, -8.465e+00, 5.146e+00, -2.194e+00, 6.459e-01, -1.251e-01, 1.437e-02, -7.402e-04),
    11: (-7.809, -1.337e-01, 1.69e-01, 6.764e-02, -1.292e+00, 3.607e+00, -5.763e+00, 6.118e+00, -4.525e+00, 2.368e+00, -8.727e-01, 2.214e-01, -3.673e-02, 3.585e-03, -1.558e-04),
    12: (-2.108, -1.644e-01, 1.237e-01, -8.963e-02, 1.859e-02, 4.822e-02, -7.844e-02, 6.863e-02, -3.972e-02, 1.57e-02, -4.231e-03, 7.632e-04, -8.8e-05, 5.86e-06, -1.714e-07),
    13: (5.206, 5.331e-02, -1.604e-01, 2.03e-01, -1.591e-01, 7.088e-02, -1.395e-02, -1.821e-03, 1.579e-03, -2.521e-04, -3.132e-05, 1.811e-05, -2.953e-06, 2.274e-07, -7.051e-09),
    14: (-13.251, 6.851e-02, -4.776e-02, -1.239e-03, 8.39e-02, -1.274e-01, 1.008e-01, -5.071e-02, 1.734e-02, -4.131e-03, 6.871e-04, -7.821e-05, 5.808e-06, -2.535e-07, 4.93e-09),
    15: (-0.479, -2.469e-01, 1.372e-01, -4.568e-02, 4.115e-03, 4.551e-03, -2.578e-03, 7.124e-04, -1.241e-04, 1.459e-05, -1.18e-06, 6.49e-08, -2.325e-09, 4.902e-11, -4.619e-13),
    16: (-7.503, -1.098e-01, 5.487e-02, -1.516e-02, -1.086e-04, 1.902e-03, -8.319e-04, 2.03e-04, -3.257e-05, 3.592e-06, -2.745e-07, 1.429e-08, -4.831e-10, 9.568e-12, -8.42e-14),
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
