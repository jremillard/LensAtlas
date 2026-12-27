"""US12147089B2/embodiment-1: miniature camera lens, 7 elements, 4.719 mm, f/1.67. RayOptics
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
EPD = 4.719 / 1.67
HALF_FIELD = 39.885

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.543, None),  # 1: stop
    (2.002, 0.859, (1.5444, 55.82)),
    (8.794, 0.07, None),
    (7.618, 0.25, (1.67, 19.39)),
    (4.621, 0.41, None),  # 5
    (-88.184, 0.357, (1.6153, 25.94)),
    (-51.598, 0.166, None),
    (-26.896, 0.35, (1.67, 19.39)),
    (1190.61, 0.17, None),
    (-5.396, 0.594, (1.5444, 55.82)),  # 10
    (-5.897, 0.045, None),
    (1.977, 0.54, (1.5444, 55.82)),
    (5.903, 0.605, None),
    (-8.515, 0.5, (1.5346, 55.69)),
    (2.843, 0.504, None),  # 15
    (0.0, 0.11, (1.5168, 64.2)),
    (0.0, 0.322, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, 3.0679e-02, -1.4867e-01, 4.1082e-01, -6.8716e-01, 7.2494e-01, -4.8601e-01, 2.0084e-01, -4.6704e-02, 4.6678e-03),
    3: (0.0, -7.8149e-02, 9.3305e-02, -6.7114e-02, 2.3047e-02, 5.0103e-03, -1.3639e-02, 9.3677e-03, -3.1709e-03, 4.572e-04),
    4: (0.0, -1.0473e-01, 1.4064e-01, -1.0942e-01, 7.2859e-02, -5.8828e-02, 4.2948e-02, -1.7982e-02, 3.1356e-03, 8.186e-05),
    5: (0.0, -1.4524e-02, -2.1366e-01, 1.3074e+00, -3.8289e+00, 6.7894e+00, -7.5522e+00, 5.1436e+00, -1.9607e+00, 3.2118e-01),
    6: (0.0, -1.8593e-02, -1.9381e-01, 8.0607e-01, -2.116e+00, 3.406e+00, -3.464e+00, 2.1551e+00, -7.463e-01, 1.1073e-01),
    7: (0.0, -3.7543e-02, -1.1712e-01, 5.5195e-01, -1.4666e+00, 2.2985e+00, -2.2514e+00, 1.3276e+00, -4.2475e-01, 5.5969e-02),
    8: (-1.0, -1.5175e-01, 4.0654e-01, -1.5245e+00, 3.4755e+00, -4.9325e+00, 4.4198e+00, -2.4682e+00, 7.9379e-01, -1.1318e-01),
    9: (-1.0, -1.8012e-02, -5.5314e-02, -3.2148e-02, 1.6103e-01, -1.7968e-01, 1.0477e-01, -3.4178e-02, 5.7673e-03, -3.7887e-04),
    10: (0.0, 1.3241e-01, -1.3503e-01, 1.1989e-02, 7.9548e-02, -6.8611e-02, 2.8346e-02, -6.6413e-03, 8.448e-04, -4.5086e-05),
    11: (-2.772, -6.9101e-02, -9.2142e-02, 2.254e-01, -2.317e-01, 1.386e-01, -4.9014e-02, 1.0066e-02, -1.1122e-03, 5.1272e-05),
    12: (-1.6222, -6.142e-02, -7.3896e-02, 7.8177e-02, -4.8193e-02, 1.8746e-02, -4.3918e-03, 6.0119e-04, -4.4445e-05, 1.3744e-06),
    13: (0.0, 1.3334e-01, -1.9797e-01, 1.2716e-01, -5.3355e-02, 1.5079e-02, -2.7821e-03, 3.1701e-04, -2.0107e-05, 5.4109e-07),
    14: (0.0, -9.7509e-02, 2.7042e-02, -1.2109e-03, 8.4387e-05, -2.0014e-04, 4.4067e-05, -2.9675e-06, -2.4039e-08, 6.7353e-09),
    15: (-5.479, -1.0806e-01, 4.8176e-02, -1.8004e-02, 5.2067e-03, -1.0243e-03, 1.2865e-04, -9.8388e-06, 4.1787e-07, -7.5709e-09),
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
