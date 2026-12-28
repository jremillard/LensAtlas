"""US12455434B2/example-2: miniature camera lens, 8 elements, 7.747 mm, f/2.29. RayOptics 0.9.12.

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
EPD = 7.747 / 2.29
HALF_FIELD = 36.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.25, None),  # 1: stop
    (2.511, 0.683, (1.544, 56.44)),
    (7.217, 0.055, None),
    (3.975, 0.272, (1.671, 19.24)),
    (2.794, 0.152, None),  # 5
    (5.552, 0.689, (1.544, 56.44)),
    (23.348, 0.654, None),
    (-46.401, 0.3, (1.544, 56.44)),
    (24.932, 0.347, None),
    (-12.09, 0.477, (1.68, 18.42)),  # 10
    (-10.152, 0.686, None),
    (-6.798, 0.297, (1.535, 55.69)),
    (-14.616, 0.045, None),
    (7.979, 0.502, (1.535, 55.69)),
    (6.357, 0.165, None),  # 15
    (2.672, 0.74, (1.535, 55.69)),
    (2.21, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 1.403, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.782097, 2.761741e-03, 4.832446e-03, -9.983651e-05, -6.516398e-03, 8.25334e-03, -4.950188e-03, 1.612172e-03, -2.738429e-04, 1.860366e-05),
    3: (0.0, -2.240932e-02, 4.610722e-02, -3.559348e-02, 8.877858e-03, 8.249083e-03, -8.51418e-03, 3.50129e-03, -7.278401e-04, 6.192342e-05),
    4: (-1.161647, -4.531387e-02, 5.215648e-02, -4.238439e-02, 1.405271e-02, 6.572578e-03, -8.382295e-03, 3.498839e-03, -7.032865e-04, 5.666109e-05),
    5: (-3.479995, -5.016011e-03, 1.594086e-02, -3.361867e-02, 5.840492e-02, -6.362332e-02, 4.274399e-02, -1.699142e-02, 3.633012e-03, -3.216883e-04),
    6: (0.0, 2.189403e-02, -1.629993e-02, 3.073025e-02, -2.184327e-02, 3.292563e-03, 6.565616e-03, -4.802901e-03, 1.311949e-03, -1.292612e-04),
    7: (0.0, -4.569668e-03, 2.886452e-02, -5.743567e-02, 7.222064e-02, -5.140755e-02, 1.909683e-02, -2.146674e-03, -6.570005e-04, 1.624377e-04),
    8: (0.0, -4.541839e-02, 1.936118e-03, -1.188772e-02, 1.451133e-02, -9.417292e-03, 1.150105e-03, 2.092745e-03, -1.171872e-03, 1.91448e-04),
    9: (0.0, -5.090638e-02, 1.231084e-02, -8.294172e-03, -6.781149e-03, 1.901274e-02, -1.666813e-02, 7.504127e-03, -1.74187e-03, 1.665266e-04),
    10: (-322.4567, -7.17834e-02, 4.14566e-02, -1.877228e-02, -1.012107e-03, 7.010336e-03, -4.003939e-03, 1.007143e-03, -1.031442e-04, 1.123616e-06),
    11: (-223.2621, -7.004843e-02, 4.948098e-02, -2.655757e-02, 4.938382e-03, 3.374672e-03, -2.486644e-03, 6.955518e-04, -9.304922e-05, 4.906474e-06),
    12: (-10.89364, 2.688175e-02, 1.513091e-03, -1.352465e-02, 7.927129e-03, -2.658843e-03, 5.731988e-04, -8.052641e-05, 6.778405e-06, -2.676742e-07),
    13: (-75.69237, 3.779411e-04, 1.599628e-02, -1.000495e-02, 2.418411e-03, -2.284435e-04, -1.643464e-05, 6.110219e-06, -5.527156e-07, 1.762515e-08),
    14: (-0.1224281, -2.397364e-02, 1.007614e-02, -6.602859e-03, 2.218656e-03, -4.584762e-04, 5.899271e-05, -4.487019e-06, 1.835362e-07, -3.14898e-09),
    15: (-0.6317043, -3.001626e-03, -2.119971e-03, -1.537473e-03, 7.345982e-04, -1.543648e-04, 1.813811e-05, -1.208904e-06, 4.267432e-08, -6.198416e-10),
    16: (-1.209155, -1.025304e-01, 3.078763e-02, -7.603582e-03, 1.256638e-03, -1.310153e-04, 8.551059e-06, -3.398274e-07, 7.546504e-09, -7.224558e-11),
    17: (-5.675228, -5.185982e-02, 1.289761e-02, -2.66644e-03, 3.703515e-04, -3.273643e-05, 1.818368e-06, -6.21031e-08, 1.196024e-09, -9.896367e-12),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
