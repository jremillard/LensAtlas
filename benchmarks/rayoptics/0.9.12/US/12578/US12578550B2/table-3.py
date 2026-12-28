"""US12578550B2/table-3: miniature camera lens, 10 elements, 6.65 mm, f/1.54. RayOptics 0.9.12.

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
EPD = 6.65 / 1.54
HALF_FIELD = 39.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.1106, 0.36, (1.544, 55.99)),  # 1: stop
    (3.211, 0.065, None),
    (3.0526, 1.072, (1.544, 55.99)),
    (52.9395, 0.035, None),
    (15.3387, 0.278, (1.639, 23.49)),  # 5
    (4.5235, 0.144, None),
    (5.2949, 0.516, (1.544, 55.99)),
    (10.4773, 0.363, None),
    (-11.0663, 0.32, (1.671, 19.24)),
    (-11.2826, 0.247, None),  # 10
    (28.9634, 0.25, (1.671, 19.24)),
    (15.1231, 0.222, None),
    (92.6848, 0.474, (1.544, 55.99)),
    (21.6576, 0.206, None),
    (-7.2015, 0.328, (1.615, 25.9)),  # 15
    (-8.3232, 0.13, None),
    (2.3616, 0.459, (1.544, 55.99)),
    (4.4564, 1.4, None),
    (31.5028, 0.414, (1.535, 55.74)),
    (3.2008, 0.499, None),  # 20
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.226, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-5.192, 1.243e-02, 4.206e-03, -3.435e-02, 7.253e-02, -8.991e-02, 7.28e-02, -4.059e-02, 1.6e-02, -4.5e-03, 8.977e-04, -1.24e-04, 1.128e-05, -6.074e-07, 1.465e-08),
    2: (-11.19, 1.465e-02, -3.932e-02, 5.98e-02, -5.88e-02, 3.677e-02, -1.377e-02, 2.141e-03, 6.319e-04, -4.792e-04, 1.421e-04, -2.492e-05, 2.683e-06, -1.648e-07, 4.441e-09),
    3: (-4.804, -3.425e-04, -9.766e-03, 2.03e-02, -1.822e-02, 9.939e-03, -3.336e-03, 6.705e-04, -7.412e-05, 3.464e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (99.0, 1.068e-02, -4.697e-02, 5.878e-02, -4.123e-02, 1.787e-02, -4.901e-03, 8.331e-04, -8.065e-05, 3.42e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (22.87, 1.362e-02, -6.35e-02, 8.899e-02, -6.78e-02, 3.181e-02, -9.391e-03, 1.704e-03, -1.739e-04, 7.661e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (4.57, -2.72e-03, -3.311e-02, 5.21e-02, -4.136e-02, 1.773e-02, -3.395e-03, -1.309e-04, 1.587e-04, -1.848e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-5.636, -1.732e-03, -1.81e-04, -6.403e-03, 1.538e-02, -1.58e-02, 8.946e-03, -2.833e-03, 4.712e-04, -3.204e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-27.25, -1.01e-03, -6.806e-04, -1.636e-03, 4.504e-03, -4.63e-03, 2.365e-03, -5.44e-04, 3.154e-05, 3.931e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (12.15, 1e-02, -7.277e-02, 2.335e-01, -4.877e-01, 7.197e-01, -7.831e-01, 6.422e-01, -3.996e-01, 1.875e-01, -6.51e-02, 1.614e-02, -2.689e-03, 2.689e-04, -1.217e-05),
    10: (9.321, 2.151e-03, -3.181e-03, -2.64e-02, 8.385e-02, -8.595e-02, -1.302e-02, 1.25e-01, -1.493e-01, 9.821e-02, -4.101e-02, 1.115e-02, -1.922e-03, 1.91e-04, -8.351e-06),
    11: (45.49, -2.434e-02, 3.189e-02, -2.182e-01, 5.866e-01, -8.831e-01, 8.252e-01, -4.895e-01, 1.741e-01, -2.602e-02, -6.114e-03, 4.105e-03, -9.446e-04, 1.074e-04, -5.03e-06),
    12: (-55.53, -2.97e-02, -1.479e-02, -1.32e-02, 1.549e-01, -3.218e-01, 3.566e-01, -2.507e-01, 1.193e-01, -3.944e-02, 9.116e-03, -1.454e-03, 1.542e-04, -9.915e-06, 2.982e-07),
    13: (-99.0, -8.789e-02, 5.746e-02, -3.196e-02, 3.333e-02, -1.764e-02, -3.997e-02, 8.049e-02, -6.858e-02, 3.46e-02, -1.122e-02, 2.372e-03, -3.171e-04, 2.438e-05, -8.219e-07),
    14: (46.2, -1.146e-01, 1.034e-01, -1.465e-01, 2.57e-01, -3.222e-01, 2.624e-01, -1.441e-01, 5.522e-02, -1.504e-02, 2.911e-03, -3.922e-04, 3.503e-05, -1.866e-06, 4.487e-08),
    15: (4.093, 2.938e-02, -3.782e-02, 2.324e-02, 4.07e-02, -8.904e-02, 7.696e-02, -3.931e-02, 1.324e-02, -3.069e-03, 4.954e-04, -5.488e-05, 3.988e-06, -1.714e-07, 3.305e-09),
    16: (1.667, 1.973e-02, -5.409e-02, 6.646e-02, -4.057e-02, 9.729e-03, 2.439e-03, -2.639e-03, 9.622e-04, -2.082e-04, 2.942e-05, -2.754e-06, 1.653e-07, -5.773e-09, 8.945e-11),
    17: (-6.788, 1.246e-02, -4.089e-02, 4.075e-02, -2.713e-02, 1.286e-02, -4.492e-03, 1.166e-03, -2.245e-04, 3.175e-05, -3.242e-06, 2.317e-07, -1.097e-08, 3.082e-10, -3.887e-12),
    18: (-15.04, 3.191e-02, -3.193e-02, 1.753e-02, -6.539e-03, 1.654e-03, -2.883e-04, 3.479e-05, -2.873e-06, 1.561e-07, -5.129e-09, 8.59e-11, -8.293e-13, 3.76e-14, -9.847e-16),
    19: (26.75, -5.82e-02, 9.762e-03, 1.853e-03, -1.663e-03, 5.263e-04, -1.012e-04, 1.303e-05, -1.166e-06, 7.361e-08, -3.27e-09, 1.002e-10, -2.017e-12, 2.403e-14, -1.285e-16),
    20: (-7.591, -3.418e-02, 7.374e-03, -7.188e-04, -2.248e-06, -2.729e-06, 3.857e-06, -8.996e-07, 1.098e-07, -8.376e-09, 4.21e-10, -1.401e-11, 2.975e-13, -3.661e-15, 1.988e-17),
}  # fmt: skip

ELEMENTS = {
    1: 1,
    2: 3,
    3: 5,
    4: 7,
    5: 9,
    6: 11,
    7: 13,
    8: 15,
    9: 17,
    10: 19,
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
# From surface 20, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[19:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
