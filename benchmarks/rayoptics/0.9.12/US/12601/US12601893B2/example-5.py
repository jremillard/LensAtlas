"""US12601893B2/example-5: wide-angle lens, 8 elements, 4.54 mm. RayOptics 0.9.12.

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
EPD = 4.54 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 46.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.963, 0.656, (1.544, 56)),  # 1: stop
    (5.865, 0.115, None),
    (8.535, 0.22, (1.68, 18.2)),
    (4.604, 0.155, None),
    (8.271, 0.322, (1.535, 55.7)),  # 5
    (-39.946, 0.329, None),
    (-17.342, 0.221, (1.65, 21.5)),
    (-198.968, 0.282, None),
    (6.045, 0.239, (1.567, 37.4)),
    (4.722, 0.323, None),  # 10
    (6.211, 0.33, (1.544, 56)),
    (-5.143, 0.15, None),
    (-5.466, 0.268, (1.635, 24)),
    (-4.743, 0.563, None),
    (14.803, 0.466, (1.535, 55.7)),  # 15
    (1.58, 0.25, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-2.011, 2.753e-02, -2.242e-02, 2.757e-01, -1.592e+00, 5.313e+00, -1.151e+01, 1.704e+01, -1.772e+01, 1.307e+01, -6.794e+00, 2.435e+00, -5.722e-01, 7.933e-02, -4.916e-03),
    2: (-34.934, -3.716e-02, 2.847e-01, -1.825e+00, 7.516e+00, -2.114e+01, 4.213e+01, -6.078e+01, 6.405e+01, -4.92e+01, 2.72e+01, -1.052e+01, 2.696e+00, -4.111e-01, 2.82e-02),
    3: (21.559, -7.271e-02, 5.071e-01, -4.149e+00, 2.349e+01, -8.893e+01, 2.337e+02, -4.377e+02, 5.923e+02, -5.807e+02, 4.086e+02, -2.01e+02, 6.566e+01, -1.278e+01, 1.123e+00),
    4: (12.983, 2.74e-02, -1.28e+00, 1.613e+01, -1.25e+02, 6.541e+02, -2.398e+03, 6.302e+03, -1.199e+04, 1.653e+04, -1.634e+04, 1.127e+04, -5.154e+03, 1.403e+03, -1.72e+02),
    5: (16.496, 1.445e-02, -6.088e-01, 6.549e+00, -4.516e+01, 2.139e+02, -7.178e+02, 1.738e+03, -3.061e+03, 3.915e+03, -3.59e+03, 2.298e+03, -9.73e+02, 2.447e+02, -2.765e+01),
    6: (-81.295, -2.58e-03, -3.906e-01, 4.572e+00, -3.299e+01, 1.561e+02, -5.077e+02, 1.169e+03, -1.933e+03, 2.304e+03, -1.961e+03, 1.162e+03, -4.548e+02, 1.057e+02, -1.104e+01),
    7: (13.393, -6.648e-02, -3.94e-01, 4.307e+00, -2.816e+01, 1.201e+02, -3.561e+02, 7.571e+02, -1.172e+03, 1.325e+03, -1.082e+03, 6.217e+02, -2.383e+02, 5.47e+01, -5.685e+00),
    8: (-99.0, -7.998e-02, -1.998e-01, 2.08e+00, -1.067e+01, 3.476e+01, -7.822e+01, 1.259e+02, -1.47e+02, 1.247e+02, -7.61e+01, 3.247e+01, -9.182e+00, 1.543e+00, -1.163e-01),
    9: (-34.475, -2.204e-01, 4.487e-01, -1.961e+00, 7.517e+00, -1.987e+01, 3.627e+01, -4.685e+01, 4.343e+01, -2.898e+01, 1.378e+01, -4.546e+00, 9.879e-01, -1.269e-01, 7.279e-03),
    10: (0.66, -2.69e-01, 3.815e-01, -1.288e+00, 3.732e+00, -7.56e+00, 1.074e+01, -1.091e+01, 7.998e+00, -4.241e+00, 1.609e+00, -4.248e-01, 7.403e-02, -7.643e-03, 3.536e-04),
    11: (5.39, -2.303e-02, 7.3e-02, -2.263e-01, 3.204e-01, -2.856e-01, 1.604e-01, -4.938e-02, 1.494e-03, 5.398e-03, -2.372e-03, 5.198e-04, -6.541e-05, 4.503e-06, -1.318e-07),
    12: (-5.584, 8.532e-03, 3.023e-01, -7.386e-01, 1.024e+00, -9.539e-01, 6.23e-01, -2.909e-01, 9.8e-02, -2.379e-02, 4.116e-03, -4.938e-04, 3.898e-05, -1.816e-06, 3.773e-08),
    13: (-1.584, 1.943e-02, 2.172e-01, -5.18e-01, 6.367e-01, -4.952e-01, 2.573e-01, -9.146e-02, 2.222e-02, -3.569e-03, 3.4e-04, -1.12e-05, -1.223e-06, 1.473e-07, -4.829e-09),
    14: (-8.645, 4.225e-02, 6.955e-02, -1.722e-01, 1.846e-01, -1.24e-01, 5.588e-02, -1.747e-02, 3.85e-03, -6.002e-04, 6.535e-05, -4.814e-06, 2.254e-07, -5.91e-09, 6.307e-11),
    15: (-6.424, -2.078e-01, 1.576e-01, -1.04e-01, 5.295e-02, -1.9e-02, 4.795e-03, -8.647e-04, 1.127e-04, -1.063e-05, 7.186e-07, -3.397e-08, 1.065e-09, -1.993e-11, 1.681e-13),
    16: (-5.336, -1.257e-01, 9.835e-02, -5.848e-02, 2.499e-02, -7.684e-03, 1.717e-03, -2.808e-04, 3.374e-05, -2.963e-06, 1.875e-07, -8.312e-09, 2.443e-10, -4.275e-12, 3.365e-14),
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
