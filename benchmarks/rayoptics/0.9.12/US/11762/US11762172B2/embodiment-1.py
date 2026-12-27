"""US11762172B2/embodiment-1: miniature camera lens, 8 elements, 8.963 mm, f/2. RayOptics 0.9.12.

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
EPD = 8.963 / 2
HALF_FIELD = 21.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.804, None),  # 1: stop
    (3.065, 1.096, (1.5444, 55.82)),
    (11.167, 0.085, None),
    (30.943, 0.354, (1.64, 23.54)),
    (-444.902, 0.07, None),  # 5
    (5.489, 0.698, (1.5444, 55.82)),
    (68.245, 0.07, None),
    (-24.177, 0.372, (1.661, 20.53)),
    (3.963, 0.609, None),
    (18.883, 0.5, (1.64, 23.54)),  # 10
    (-54.74, 0.907, None),
    (-8.049, 0.94, (1.661, 20.53)),
    (-6.157, 0.43, None),
    (-11.043, 0.5, (1.5444, 55.82)),
    (194.201, 0.222, None),  # 15
    (5.812, 0.628, (1.5444, 55.82)),
    (3.674, 0.813, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.85, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.4735, -1.2508e-04, -1.4992e-04, 2.4489e-04, -1.7474e-04, 4.624e-05, -7.1593e-06, 6.4734e-07, -2.0285e-08, -8.4672e-10),
    3: (-18.23, 8.4728e-03, -1.034e-02, 6.0075e-03, -1.9823e-03, 4.0255e-04, -5.1962e-05, 3.9219e-06, -1.0339e-07, -4.1327e-09),
    4: (-1000.0, 2.6404e-02, -1.7046e-02, 1.1545e-02, -4.2422e-03, 9.7999e-04, -1.3362e-04, 9.587e-06, -2.9915e-07, 1.3953e-09),
    5: (-928.75, 9.3217e-03, 2.7727e-03, 8.6732e-04, -7.2915e-04, 2.3009e-04, -2.8956e-05, 3.2026e-06, -4.3831e-07, -2.3293e-08),
    6: (-4.4034, -1.1091e-02, 1.4485e-02, -7.9644e-03, 2.6545e-03, -5.7712e-04, 8.5922e-05, -6.0613e-06, 6.2788e-08, -5.3036e-08),
    7: (-999.97, 8.4198e-03, -1.0844e-02, 4.8664e-03, -1.3954e-03, 3.1584e-04, -4.4793e-05, 1.2716e-06, -1.3181e-07, 7.8785e-08),
    8: (-999.36, 1.1048e-02, -1.3306e-02, 9.1829e-03, -3.3998e-03, 6.6095e-04, -3.5105e-05, -1.3169e-05, 2.1638e-06, -1.8193e-08),
    9: (-0.023935, 6.8119e-03, -2.8023e-03, 5.474e-03, -2.1879e-03, 3.5811e-04, 7.0563e-05, -3.9244e-05, 4.3923e-06, 1.0146e-07),
    10: (63.313, -6.7616e-03, -1.7313e-03, 1.7666e-03, -1.0698e-03, 6.325e-04, -2.0022e-04, 3.4469e-05, -2.4137e-06, -2.6295e-08),
    11: (651.89, -5.2509e-03, -2.1686e-03, -7.4829e-04, 5.7735e-04, -2.0964e-04, 6.1125e-05, -1.062e-05, 6.1464e-07, 4.0868e-08),
    12: (14.937, -1.5309e-03, -1.4564e-03, 2.1522e-04, -1.6218e-03, 1.0762e-03, -3.2814e-04, 4.4723e-05, -8.1011e-07, -1.4774e-07),
    13: (-3.8508, -9.4839e-03, 3.0494e-03, -1.0941e-03, -4.3396e-04, 3.5708e-04, -9.7648e-05, 1.4677e-05, -1.4661e-06, 9.1336e-08),
    14: (14.442, -5.147e-03, -5.4492e-03, 4.1435e-03, -2.6938e-03, 9.8124e-04, -1.856e-04, 1.7204e-05, -7.7431e-07, 2.8274e-08),
    15: (-1000.0, 2.9949e-03, 3.6439e-03, -4.2396e-03, 1.5004e-03, -2.6947e-04, 2.6152e-05, -1.3084e-06, 3.0423e-08, -4.0536e-10),
    16: (-71.861, -1.4905e-02, 4.8002e-03, -1.5931e-03, 3.5157e-04, -4.7016e-05, 3.5908e-06, -1.3548e-07, 2.5791e-09, -7.8252e-11),
    17: (-18.595, -2.1813e-02, 3.7393e-03, -7.5453e-04, 1.1765e-04, -1.2405e-05, 7.4781e-07, -2.4679e-08, 1.3178e-09, -5.9347e-11),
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
