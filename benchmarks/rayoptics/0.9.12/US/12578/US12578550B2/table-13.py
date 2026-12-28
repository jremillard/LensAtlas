"""US12578550B2/table-13: miniature camera lens, 10 elements, 6.85 mm, f/1.586. RayOptics 0.9.12.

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
EPD = 6.85 / 1.586
HALF_FIELD = 38.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.1154, 0.36, (1.544, 55.99)),  # 1: stop
    (3.1537, 0.113, None),
    (3.0043, 1.055, (1.544, 55.99)),
    (46.5492, 0.035, None),
    (14.8696, 0.261, (1.639, 23.49)),  # 5
    (4.5616, 0.179, None),
    (5.3635, 0.5, (1.544, 55.99)),
    (10.4682, 0.408, None),
    (-11.2542, 0.356, (1.671, 19.24)),
    (-11.075, 0.284, None),  # 10
    (28.687, 0.255, (1.671, 19.24)),
    (14.0516, 0.242, None),
    (58.0636, 0.537, (1.544, 55.99)),
    (21.641, 0.204, None),
    (-7.078, 0.336, (1.615, 25.9)),  # 15
    (-8.336, 0.116, None),
    (2.4345, 0.456, (1.544, 55.99)),
    (4.4524, 1.424, None),
    (35.3681, 0.407, (1.535, 55.74)),
    (3.1916, 0.499, None),  # 20
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.197, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-5.106, 9.495e-03, -9.918e-04, 4.597e-04, -3.425e-03, 5.468e-03, -5.265e-03, 3.423e-03, -1.552e-03, 4.971e-04, -1.12e-04, 1.738e-05, -1.768e-06, 1.061e-07, -2.847e-09),
    2: (-11.35, 7.702e-03, -1.313e-02, 2.103e-02, -3.345e-02, 3.987e-02, -3.426e-02, 2.137e-02, -9.696e-03, 3.187e-03, -7.49e-04, 1.225e-04, -1.322e-05, 8.465e-07, -2.433e-08),
    3: (-4.712, -3.847e-03, 2.798e-03, 1.151e-03, -2.362e-03, 1.833e-03, -7.292e-04, 1.583e-04, -1.801e-05, 8.433e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (99.0, 3.446e-03, -2.096e-02, 2.308e-02, -1.43e-02, 5.549e-03, -1.382e-03, 2.162e-04, -1.955e-05, 7.856e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (25.64, 4.424e-03, -2.531e-02, 3.091e-02, -2.039e-02, 8.469e-03, -2.257e-03, 3.773e-04, -3.639e-05, 1.553e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (4.541, -5.057e-03, -1.723e-02, 2.967e-02, -3.041e-02, 2.042e-02, -8.846e-03, 2.377e-03, -3.594e-04, 2.315e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-5.197, -2.95e-03, 4.661e-03, -9.244e-03, 9.447e-03, -5.082e-03, 1.467e-03, -1.528e-04, -1.963e-05, 4.435e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-27.7, 1.409e-04, -3.477e-03, 5.717e-03, -6.655e-03, 5.001e-03, -2.377e-03, 7.286e-04, -1.328e-04, 1.082e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (11.04, 4.631e-03, -2.885e-02, 6.986e-02, -1.046e-01, 9.635e-02, -4.958e-02, 6.408e-03, 8.775e-03, -6.072e-03, 1.599e-03, -5.562e-05, -7.01e-05, 1.615e-05, -1.164e-06),
    10: (10.99, 6.871e-03, -2.732e-02, 7.457e-02, -1.596e-01, 2.602e-01, -3.141e-01, 2.774e-01, -1.784e-01, 8.317e-02, -2.774e-02, 6.44e-03, -9.879e-04, 8.992e-05, -3.675e-06),
    11: (41.65, -1.872e-02, -4.892e-03, 1.041e-02, -5.562e-02, 1.544e-01, -2.415e-01, 2.401e-01, -1.612e-01, 7.508e-02, -2.437e-02, 5.416e-03, -7.861e-04, 6.719e-05, -2.564e-06),
    12: (-62.06, -3.683e-02, 2.692e-02, -3.997e-02, 3.125e-02, 9.921e-03, -5.183e-02, 5.988e-02, -3.969e-02, 1.717e-02, -5.014e-03, 9.826e-04, -1.24e-04, 9.118e-06, -2.964e-07),
    13: (-47.24, -7.805e-02, 5.895e-02, 2.203e-06, -1.25e-01, 2.516e-01, -2.845e-01, 2.121e-01, -1.094e-01, 3.971e-02, -1.011e-02, 1.768e-03, -2.02e-04, 1.359e-05, -4.072e-07),
    14: (50.42, -1.065e-01, 1.065e-01, -1.099e-01, 1.095e-01, -9.455e-02, 6.154e-02, -2.893e-02, 9.856e-03, -2.455e-03, 4.46e-04, -5.778e-05, 5.061e-06, -2.682e-07, 6.475e-09),
    15: (4.558, 1.173e-02, 8.991e-03, -1.754e-02, 2.847e-02, -3.38e-02, 2.389e-02, -1.057e-02, 3.095e-03, -6.17e-04, 8.434e-05, -7.768e-06, 4.589e-07, -1.557e-08, 2.268e-10),
    16: (1.466, 6.906e-03, -2.143e-02, 3.271e-02, -2.455e-02, 9.234e-03, -1.258e-03, -3.621e-04, 2.177e-04, -5.231e-05, 7.525e-06, -6.921e-07, 4.005e-08, -1.334e-09, 1.955e-11),
    17: (-6.979, 5.898e-03, -2.848e-02, 2.991e-02, -2.046e-02, 9.463e-03, -3.084e-03, 7.273e-04, -1.258e-04, 1.602e-05, -1.484e-06, 9.733e-08, -4.279e-09, 1.129e-10, -1.35e-12),
    18: (-14.83, 2.773e-02, -2.856e-02, 1.827e-02, -8.958e-03, 3.214e-03, -8.358e-04, 1.581e-04, -2.182e-05, 2.191e-06, -1.583e-07, 8.006e-09, -2.688e-10, 5.378e-12, -4.848e-14),
    19: (27.45, -6.511e-02, 2.167e-02, -5.799e-03, 1.117e-03, -1.26e-04, 3.9e-06, 1.045e-06, -1.835e-07, 1.546e-08, -8.083e-10, 2.746e-11, -5.93e-13, 7.428e-15, -4.122e-17),
    20: (-7.447, -4.526e-02, 1.908e-02, -6.349e-03, 1.578e-03, -2.899e-04, 3.944e-05, -3.993e-06, 3.006e-07, -1.67e-08, 6.727e-10, -1.905e-11, 3.589e-13, -4.029e-15, 2.036e-17),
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
