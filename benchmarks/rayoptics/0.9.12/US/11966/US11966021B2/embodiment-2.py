"""US11966021B2/embodiment-2: miniature camera lens, 9 elements, 7.719 mm, f/1.96. RayOptics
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
EPD = 7.719 / 1.96
HALF_FIELD = 38.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, None),  # 1: stop
    (195.599, 0.203, (1.6701, 19.39)),
    (14.982, 0.038, None),
    (4.936, 0.287, (1.6449, 22.54)),
    (7.08, 0.064, None),  # 5
    (6.392, 1.03, (1.5444, 55.82)),
    (-12.818, 0.112, None),
    (10.714, 0.562, (1.6359, 23.82)),
    (7.008, 1.463, None),
    (33.201, 0.352, (1.6153, 25.94)),  # 10
    (25.397, 0.257, None),
    (-38.755, 0.962, (1.5346, 55.69)),
    (-24.159, 0.018, None),
    (-27.054, 0.506, (1.661, 20.53)),
    (15.839, 0.299, None),  # 15
    (2.462, 0.891, (1.5661, 37.71)),
    (5.733, 2.208, None),
    (-6.221, 0.819, (1.6701, 19.39)),
    (14.848, 0.245, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.094, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-244.88, -7.3004e-03, 8.9008e-03, -6.982e-03, 2.1914e-03, 1.7299e-04, -3.425e-04, 1.0589e-04, -1.4569e-05, 7.8202e-07),
    3: (-49.719, -4.3561e-02, 6.9196e-02, -6.3796e-02, 3.6005e-02, -1.292e-02, 2.9533e-03, -4.1508e-04, 3.2348e-05, -1.0494e-06),
    4: (4.3497, -4.4523e-02, 4.5113e-02, -3.5471e-02, 1.6197e-02, -4.0709e-03, 3.6513e-04, 6.215e-05, -1.7568e-05, 1.1611e-06),
    5: (-7.8912, 2.9813e-02, -6.4928e-02, 7.4599e-02, -5.475e-02, 2.6886e-02, -8.7654e-03, 1.8118e-03, -2.1376e-04, 1.091e-05),
    6: (7.2715, 2.8081e-02, -5.5822e-02, 5.4597e-02, -3.534e-02, 1.5597e-02, -4.6712e-03, 9.025e-04, -1.0059e-04, 4.8583e-06),
    7: (-6.8145, 9.3942e-04, -1.1094e-02, 1.1162e-02, -6.7832e-03, 2.8342e-03, -8.2352e-04, 1.5732e-04, -1.7536e-05, 8.489e-07),
    8: (1.1593, -7.5179e-04, -8.6396e-03, 9.3332e-03, -5.0628e-03, 1.7794e-03, -4.1787e-04, 6.4318e-05, -5.9728e-06, 2.5513e-07),
    9: (7.7018, -4.6353e-03, -1.5016e-03, 1.1899e-03, -3.0899e-04, -1.7136e-05, 3.013e-05, -7.2871e-06, 7.2075e-07, -2.542e-08),
    10: (174.41, 4.5452e-03, -1.1382e-02, 4.9136e-03, -1.4554e-03, 2.6397e-04, -2.0931e-05, -1.8356e-06, 5.3443e-07, -3.2068e-08),
    11: (87.017, 2.3603e-02, -2.4286e-02, 1.0875e-02, -3.4992e-03, 7.9134e-04, -1.1924e-04, 1.0973e-05, -5.2524e-07, 8.8023e-09),
    12: (179.06, 1.771e-02, -1.6603e-02, 7.4482e-03, -2.4551e-03, 5.9322e-04, -9.7618e-05, 1.015e-05, -5.9492e-07, 1.4887e-08),
    13: (64.722, -1.5639e-02, 1.1434e-03, -8.4034e-04, 6.0407e-04, -2.0546e-04, 3.7868e-05, -3.9113e-06, 2.1366e-07, -4.8096e-09),
    14: (51.85, 1.8408e-05, -1.0597e-04, -2.3752e-04, 2.5548e-04, -9.8832e-05, 1.8861e-05, -1.9641e-06, 1.0877e-07, -2.5615e-09),
    15: (-200.0, -2.0208e-02, 7.7692e-03, -2.1758e-03, 4.8846e-04, -8.2418e-05, 9.3564e-06, -6.5202e-07, 2.4916e-08, -3.9825e-10),
    16: (-5.5671, 5.334e-03, -2.2175e-03, 4.0924e-04, -7.7498e-05, 1.1425e-05, -1.1509e-06, 7.2267e-08, -2.4937e-09, 3.5685e-11),
    17: (-1.8998, 1.0855e-02, -3.1056e-03, 4.0019e-04, -3.6266e-05, 2.2851e-06, -9.3064e-08, 2.1573e-09, -2.0574e-11, -3.8647e-14),
    18: (-1.3205, -6.786e-03, 1.6035e-03, -2.0843e-04, 2.1083e-05, -1.4805e-06, 6.6457e-08, -1.8112e-09, 2.7338e-11, -1.7568e-13),
    19: (4.0131, -2.3632e-03, -3.3992e-04, 8.3899e-05, -8.2439e-06, 4.3996e-07, -1.3524e-08, 2.3451e-10, -2.0485e-12, 6.3116e-15),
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
