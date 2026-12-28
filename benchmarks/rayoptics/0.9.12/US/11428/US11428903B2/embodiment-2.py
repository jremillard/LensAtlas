"""US11428903B2/embodiment-2: miniature camera lens, 6 elements, 4.057 mm, f/1.84. RayOptics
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
EPD = 4.057 / 1.84
HALF_FIELD = 37.18

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.401, None),  # 1: stop
    (2.0, 0.337, (1.5462, 55.95)),
    (2.536, 0.07, None),
    (2.82, 0.461, (1.6682, 20.4)),
    (1.405, 0.136, None),  # 5
    (3.064, 0.122, (1.5462, 55.95)),
    (3.02, 0.014, None),
    (2.596, 0.29, (1.6682, 20.4)),
    (-25.312, -0.009, None),
    (8.33, 0.306, (1.5462, 55.95)),  # 10
    (-3.512, 1.865, None),
    (-3.955, 0.251, (1.5142, 56.26)),
    (2.639, 0.35, None),
    (0.0, 0.21, (1.5187, 64.17)),
    (0.0, 0.261, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.91434, -3.6392e-02, 1.7992e-02, -1.3909e-01, 2.9768e-01, -3.4975e-01, 1.7681e-01, -3.1063e-02),
    3: (-126.63, 1.3139e-01, -2.2489e-01, 4.5038e-01, -1.4285e-01, -1.9035e-01, -1.2109e-01, 1.5165e-01),
    4: (1.3329, -3.7122e-01, 5.4642e-01, -2.9404e-01, 3.0769e-02, 4.3892e-02, -2.2254e-01, 1.3794e-01),
    5: (-2.8599, -3.181e-01, 4.4798e-01, -6.3738e-01, 1.2449e+00, -2.3537e+00, 2.2718e+00, -8.5571e-01),
    6: (1.8274, -1.3814e-01, -8.5413e-02, 8.7772e-02, -6.473e-01, 1.6254e+00, -1.3157e+00, 2.477e-01),
    7: (-170.21, 2.0886e-01, -1.2849e+00, 2.2233e+00, -2.7513e+00, 2.4406e+00, -1.0018e+00, 4.1149e-02),
    8: (5.5269, -4.1809e-01, 5.6196e-01, -8.4131e-01, 6.2301e-01, -1.2884e+00, 2.21e+00, -1.1506e+00),
    9: (-252540.0, 5.9102e-01, -1.3165e+00, 5.7395e-01, 9.4824e-02, 4.3569e-01, -3.32e-01, -6.645e-03),
    10: (-2322.8, 7.9734e-01, -1.449e+00, 2.2451e-02, 1.5405e+00, -9.1333e-01, 6.2504e-02, 6.5834e-04),
    11: (2.1102, -6.2538e-02, 3.2147e-01, -5.163e-01, 3.4597e-01, -1.1094e-01, 3.7168e-04, 8.397e-04),
    12: (-0.73607, -4.073e-01, 6.6957e-02, 3.8912e-03, 5.4575e-03, 9.7609e-03, 1.2532e-03, -7.1057e-03),
    13: (0.035932, -3.8395e-01, 1.725e-01, -6.0988e-02, 2.4045e-02, -8.5281e-03, 1.7397e-03, -1.4354e-04),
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
