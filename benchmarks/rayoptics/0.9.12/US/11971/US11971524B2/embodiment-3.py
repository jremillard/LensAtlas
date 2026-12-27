"""US11971524B2/embodiment-3: miniature camera lens, 7 elements, 5.363 mm, f/1.85. RayOptics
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
EPD = 5.363 / 1.85
HALF_FIELD = 42.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.617, None),  # 1: stop
    (1.934, 0.841, (1.4983, 65.06)),
    (24.956, 0.083, None),
    (43.511, 0.24, (1.67, 19.39)),
    (5.753, 0.411, None),  # 5
    (-45.278, 0.246, (1.6153, 25.94)),
    (-48.401, 0.089, None),
    (-36.77, 0.294, (1.5444, 55.82)),
    (-47.224, 0.435, None),
    (10.129, 0.347, (1.5661, 37.71)),  # 10
    (8.512, 0.396, None),
    (2.194, 0.511, (1.5444, 55.82)),
    (4.77, 1.118, None),
    (-1.391, 0.598, (1.5346, 55.69)),
    (-3.343, 0.141, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.147, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.067, 9.9869e-03, 2.6404e-02, -4.5656e-02, 7.5133e-02, -8.6771e-02, 6.3025e-02, -2.6749e-02, 6.0098e-03, -5.5347e-04),
    3: (-85.876, 2.9852e-02, -3.4023e-02, 6.2076e-02, -1.0061e-01, 1.039e-01, -6.7591e-02, 2.6887e-02, -5.9251e-03, 5.4794e-04),
    4: (-38.598, 6.3347e-02, -5.2039e-02, 4.1765e-02, -3.9457e-02, 3.5304e-02, -1.7026e-02, 5.6154e-04, 2.8943e-03, -7.8504e-04),
    5: (9.8259, 3.8976e-02, 5.113e-02, -3.734e-01, 1.0715e+00, -1.8084e+00, 1.8712e+00, -1.1562e+00, 3.9021e-01, -5.4953e-02),
    6: (76.7, -1.1506e-02, 7.4534e-02, -4.7668e-01, 1.2818e+00, -2.1011e+00, 2.1198e+00, -1.2859e+00, 4.286e-01, -5.9913e-02),
    7: (-5.4395, 8.5147e-03, -1.836e-02, -3.0504e-02, 5.5029e-02, -4.408e-02, 1.2167e-02, 4.8379e-03, -3.3624e-03, 4.9039e-04),
    8: (-25.231, -3.3274e-02, 1.6444e-02, -6.4301e-02, 9.6438e-02, -8.7158e-02, 5.7947e-02, -2.4484e-02, 5.6725e-03, -5.7263e-04),
    9: (10.52, -6.5484e-02, 6.196e-02, -1.2979e-01, 1.6455e-01, -1.3575e-01, 7.3209e-02, -2.3545e-02, 4.0557e-03, -2.9086e-04),
    10: (11.281, -8.5825e-02, 1.0938e-01, -1.3913e-01, 1.2388e-01, -8.1681e-02, 3.6478e-02, -1.0214e-02, 1.6061e-03, -1.0718e-04),
    11: (-35.294, -1.2919e-01, 1.0965e-01, -7.7007e-02, 4.1311e-02, -1.7531e-02, 5.2552e-03, -9.6882e-04, 9.6123e-05, -3.9003e-06),
    12: (-1.9961, -5.0881e-02, -1.3077e-03, 2.3972e-04, 3.7611e-04, -3.2996e-04, 1.1712e-04, -1.9202e-05, 1.4816e-06, -4.3889e-08),
    13: (-6.1583, 3.1762e-02, -4.6992e-02, 2.0639e-02, -6.1e-03, 1.2452e-03, -1.6675e-04, 1.3802e-05, -6.4035e-07, 1.2836e-08),
    14: (-4.3271, -3.9826e-02, 9.868e-03, -1.6799e-04, -2.4188e-04, 4.3633e-05, -3.7803e-06, 1.8541e-07, -4.9615e-09, 5.652e-11),
    15: (-119.03, -2.0999e-02, 1.6471e-03, 1.0362e-03, -3.425e-04, 4.8686e-05, -3.9305e-06, 1.8732e-07, -4.9097e-09, 5.4434e-11),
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
