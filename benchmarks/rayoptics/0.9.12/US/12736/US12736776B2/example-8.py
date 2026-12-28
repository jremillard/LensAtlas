"""US12736776B2/example-8: wide-angle lens, 8 elements, 4.49 mm. RayOptics 0.9.12.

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
EPD = 4.49 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 46.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.917, 0.702, (1.497, 81.6)),  # 1: stop
    (5.968, 0.1, None),
    (8.033, 0.22, (1.755, 27.5)),
    (4.35, 0.108, None),
    (6.185, 0.328, (1.535, 55.7)),  # 5
    (74.047, 0.339, None),
    (-56.093, 0.22, (1.65, 21.5)),
    (51.591, 0.285, None),
    (5.121, 0.227, (1.567, 37.4)),
    (3.74, 0.261, None),  # 10
    (6.09, 0.403, (1.544, 56)),
    (-3.979, 0.15, None),
    (-6.12, 0.237, (1.635, 24)),
    (-6.225, 0.901, None),
    (50.042, 0.3, (1.535, 55.7)),  # 15
    (1.659, 0.25, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.359, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-1.785, 3.502e-02, -6.545e-02, 3.65e-01, -1.447e+00, 4.011e+00, -7.885e+00, 1.109e+01, -1.122e+01, 8.156e+00, -4.21e+00, 1.504e+00, -3.529e-01, 4.891e-02, -3.031e-03),
    2: (-32.039, -3.396e-02, 2.708e-01, -1.865e+00, 8.173e+00, -2.421e+01, 5.031e+01, -7.512e+01, 8.152e+01, -6.432e+01, 3.648e+01, -1.447e+01, 3.806e+00, -5.959e-01, 4.2e-02),
    3: (19.971, -5.681e-02, 3.638e-01, -2.842e+00, 1.559e+01, -5.791e+01, 1.507e+02, -2.819e+02, 3.838e+02, -3.81e+02, 2.729e+02, -1.373e+02, 4.604e+01, -9.23e+00, 8.364e-01),
    4: (12.084, 2.307e-02, -1.016e+00, 1.23e+01, -9.465e+01, 5.012e+02, -1.881e+03, 5.084e+03, -9.972e+03, 1.417e+04, -1.443e+04, 1.024e+04, -4.813e+03, 1.344e+03, -1.689e+02),
    5: (12.646, -3.095e-02, 3.415e-01, -3.997e+00, 3.05e+01, -1.579e+02, 5.747e+02, -1.501e+03, 2.841e+03, -3.899e+03, 3.835e+03, -2.634e+03, 1.197e+03, -3.238e+02, 3.939e+01),
    6: (0.0, -3.355e-02, 4.128e-01, -4.721e+00, 3.426e+01, -1.685e+02, 5.798e+02, -1.424e+03, 2.522e+03, -3.222e+03, 2.938e+03, -1.862e+03, 7.795e+02, -1.935e+02, 2.157e+01),
    7: (-99.0, -5.437e-02, -4.686e-01, 5.193e+00, -3.429e+01, 1.47e+02, -4.35e+02, 9.15e+02, -1.387e+03, 1.518e+03, -1.186e+03, 6.443e+02, -2.307e+02, 4.885e+01, -4.619e+00),
    8: (-99.0, -7.047e-02, -1.971e-01, 2.157e+00, -1.155e+01, 3.901e+01, -9.063e+01, 1.498e+02, -1.789e+02, 1.545e+02, -9.563e+01, 4.126e+01, -1.178e+01, 1.995e+00, -1.517e-01),
    9: (-41.861, -2.046e-01, 2.402e-01, -3.091e-01, 9.498e-02, 1.205e+00, -4.061e+00, 7.181e+00, -8.225e+00, 6.458e+00, -3.521e+00, 1.315e+00, -3.211e-01, 4.624e-02, -2.974e-03),
    10: (-5.652, -2.783e-01, 4.192e-01, -1.292e+00, 3.386e+00, -6.611e+00, 9.523e+00, -1.012e+01, 7.923e+00, -4.535e+00, 1.869e+00, -5.379e-01, 1.025e-01, -1.16e-02, 5.911e-04),
    11: (5.445, -3.646e-02, 2.119e-01, -6.352e-01, 1.096e+00, -1.349e+00, 1.219e+00, -8.021e-01, 3.806e-01, -1.29e-01, 3.083e-02, -5.051e-03, 5.389e-04, -3.364e-05, 9.299e-07),
    12: (-10.894, 9.292e-03, 3.231e-01, -7.435e-01, 9.282e-01, -7.824e-01, 4.84e-01, -2.28e-01, 8.221e-02, -2.234e-02, 4.459e-03, -6.294e-04, 5.926e-05, -3.332e-06, 8.457e-08),
    13: (-0.634, 4.758e-02, 2.317e-01, -6.682e-01, 8.677e-01, -6.871e-01, 3.65e-01, -1.361e-01, 3.609e-02, -6.659e-03, 7.959e-04, -4.908e-05, -4.199e-07, 2.645e-07, -1.188e-08),
    14: (-15.398, 6.316e-02, 5.835e-02, -2.257e-01, 2.765e-01, -1.916e-01, 8.403e-02, -2.434e-02, 4.686e-03, -5.767e-04, 3.856e-05, -1.744e-07, -1.899e-07, 1.4e-08, -3.426e-10),
    15: (11.18, -2.467e-01, 1.921e-01, -1.245e-01, 6.037e-02, -2.04e-02, 4.824e-03, -8.122e-04, 9.86e-05, -8.651e-06, 5.435e-07, -2.383e-08, 6.922e-10, -1.196e-11, 9.307e-14),
    16: (-6.299, -1.39e-01, 1.169e-01, -7.34e-02, 3.292e-02, -1.051e-02, 2.399e-03, -3.944e-04, 4.689e-05, -4.026e-06, 2.467e-07, -1.052e-08, 2.961e-10, -4.948e-12, 3.717e-14),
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
