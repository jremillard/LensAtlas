"""US12105258B2/embodiment-1: miniature camera lens, 9 elements, 6.487 mm, f/2. RayOptics 0.9.12.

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
EPD = 6.487 / 2
HALF_FIELD = 42.555

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.219, None),  # 1: stop
    (4.646, 0.243, (1.5444, 55.82)),
    (2.636, 0.028, None),
    (2.074, 0.826, (1.5444, 55.82)),
    (45.192, 0.069, None),  # 5
    (8.618, 0.2, (1.6359, 23.82)),
    (4.364, 0.613, None),
    (-16.188, 0.442, (1.5444, 55.82)),
    (-7.141, 0.04, None),
    (-16.636, 0.204, (1.6153, 25.94)),  # 10
    (25.787, 0.174, None),
    (83.149, 1.029, (1.5444, 55.82)),
    (43.293, 0.338, None),
    (3.464, 0.531, (1.5346, 55.69)),
    (17.751, 1.323, None),  # 15
    (9.543, 0.981, (1.5661, 37.71)),
    (18.035, 0.49, None),
    (-7.297, 0.2, (1.545, 55.81)),
    (4.685, 0.104, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.61, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.3966, -9.3096e-03, 9.2321e-03, -7.8166e-03, 4.0479e-03, -9.953e-04, -8.2513e-05, 1.2748e-04, -3.282e-05, 2.952e-06),
    3: (-4.5429, -1.003e-01, 1.4298e-01, -1.629e-01, 1.3919e-01, -8.4281e-02, 3.4731e-02, -9.2005e-03, 1.4064e-03, -9.3966e-05),
    4: (0.30481, -1.2437e-01, 1.351e-01, -1.554e-01, 1.3514e-01, -8.5137e-02, 3.672e-02, -1.0255e-02, 1.6645e-03, -1.1985e-04),
    5: (-338.73, 9.0115e-03, -8.6152e-03, 9.1337e-03, -1.0615e-02, 8.6508e-03, -4.4535e-03, 1.4055e-03, -2.5379e-04, 2.0255e-05),
    6: (-77.036, 2.2796e-03, -5.3514e-03, 1.2298e-02, -1.1791e-02, 7.8187e-03, -3.3192e-03, 8.5775e-04, -1.2553e-04, 8.1914e-06),
    7: (3.0216, -2.5294e-02, 1.2327e-02, -2.5268e-03, -1.5536e-03, 2.3347e-03, -1.4211e-03, 4.9003e-04, -9.2315e-05, 7.3432e-06),
    8: (81.094, -1.7684e-02, 3.5366e-03, -1.3541e-02, 1.6279e-02, -1.3557e-02, 7.6177e-03, -2.6657e-03, 5.2874e-04, -4.4957e-05),
    9: (12.961, -1.9686e-02, 1.5475e-02, -2.7923e-02, 2.8859e-02, -2.0011e-02, 9.5338e-03, -2.9161e-03, 5.0875e-04, -3.7809e-05),
    10: (71.118, -2.9184e-02, 7.6391e-03, -9.7531e-03, 1.1877e-02, -9.4153e-03, 4.8882e-03, -1.5773e-03, 2.8015e-04, -2.0517e-05),
    11: (-75.234, -2.457e-02, -5.9422e-03, 1.1523e-02, -9.0071e-03, 4.3613e-03, -1.3141e-03, 2.3706e-04, -2.3099e-05, 9.3083e-07),
    12: (200.0, -1.5549e-02, -2.2914e-04, 2.8538e-03, -2.2171e-03, 9.4445e-04, -2.2705e-04, 3.1376e-05, -2.3573e-06, 7.5368e-08),
    13: (99.0, -4.1222e-02, 8.9755e-03, -2.409e-03, 6.1263e-04, -1.2983e-04, 1.8918e-05, -1.6053e-06, 7.6629e-08, -1.8626e-09),
    14: (-2.1271, -1.2167e-02, 3.6721e-03, -1.3867e-03, 2.6293e-04, -5.9498e-05, 1.474e-05, -2.3678e-06, 1.9323e-07, -6.0886e-09),
    15: (-126.45, 1.2567e-02, -1.4633e-03, 2.3209e-04, -3.8603e-04, 1.402e-04, -2.4395e-05, 2.3054e-06, -1.1345e-07, 2.2769e-09),
    16: (-3.4788, -1.8564e-02, -1.3611e-03, 5.0378e-04, -5.1917e-05, -4.9801e-06, 1.228e-06, -2.5444e-08, -6.5673e-09, 3.3689e-10),
    17: (-5.0801, -8.465e-03, -4.2939e-03, 1.3451e-03, -2.4514e-04, 2.8179e-05, -2.0106e-06, 8.8127e-08, -2.2343e-09, 2.5718e-11),
    18: (-3.6481, -2.3655e-02, 2.4541e-03, -9.9854e-05, 3.2131e-06, -1.403e-07, 2.7723e-10, 3.6163e-10, -1.4625e-11, 1.7727e-13),
    19: (-1.6413, -2.4412e-02, 3.2201e-03, -2.6104e-04, 1.3328e-05, -4.1545e-07, 5.4153e-09, 8.9599e-11, -3.8415e-12, 3.4379e-14),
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
