"""US11314059B2/embodiment-3: miniature camera lens, 7 elements, 4.755 mm, f/1.55. RayOptics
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
EPD = 4.755 / 1.55
HALF_FIELD = 39.52

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.44, None),  # 1: stop
    (2.724, 0.605, (1.855, 32.17)),
    (3.516, 0.04, None),
    (2.916, 0.403, (1.7902, 25.75)),
    (2.989, 0.584, None),  # 5
    (23.814, 0.386, (1.6667, 20.53)),
    (6.093, 0.045, None),
    (10.017, 0.674, (1.5462, 55.82)),
    (-53.883, 0.236, None),
    (2.646, 0.383, (1.6407, 23.82)),  # 10
    (1.959, 0.115, None),
    (1.919, 0.512, (1.5462, 55.82)),
    (5.068, 0.214, None),
    (2.136, 0.849, (1.5363, 55.69)),
    (1.744, 0.535, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.687, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.8193, -5.1742e-03, -2.8479e-03, -1.5153e-04, 1.0122e-03, -7.8917e-04, 1.8222e-04, -1.7631e-05),
    3: (-22.308, -3.5521e-02, 3.3075e-02, -1.8365e-02, 6.041e-03, -1.4643e-03, 2.662e-04, -2.4018e-05),
    4: (0.44445, -9.5367e-02, 6.2222e-02, -3.1016e-02, 1.1503e-02, -4.2707e-03, 1.4544e-03, -2.0744e-04),
    5: (3.5795, -1.72e-02, -2.2472e-02, 6.1952e-02, -9.7454e-02, 7.6109e-02, -3.1493e-02, 5.3136e-03),
    6: (73.295, -6.507e-02, 6.9685e-02, -1.6084e-01, 1.7475e-01, -1.1567e-01, 3.9849e-02, -4.7532e-03),
    7: (-200.4, -6.1337e-02, 1.0024e-01, -1.9885e-01, 1.8181e-01, -9.9446e-02, 3.1698e-02, -4.2334e-03),
    8: (-195.56, -6.5179e-02, 9.3887e-02, -1.1321e-01, 6.7246e-02, -1.8825e-02, 2.3684e-03, -9.3794e-05),
    9: (357.38, -7.5412e-02, 3.9487e-02, -3.0308e-02, 1.1164e-02, 5.7531e-04, -1.5632e-03, 3.0079e-04),
    10: (-126.42, -8.6263e-03, -1.3603e-02, 3.9098e-02, -4.2061e-02, 1.8815e-02, -3.9109e-03, 3.1538e-04),
    11: (-36.873, -1.074e-01, 5.5458e-02, 1.5257e-02, -3.2546e-02, 1.4378e-02, -2.6911e-03, 1.8665e-04),
    12: (-8.791, 2.5416e-02, -1.0535e-01, 9.0206e-02, -4.1291e-02, 9.8058e-03, -1.1599e-03, 5.5034e-05),
    13: (-347.78, 8.1064e-02, -1.2737e-01, 7.5828e-02, -2.5283e-02, 4.7347e-03, -4.5802e-04, 1.7767e-05),
    14: (-23.143, -1.4872e-01, 4.7238e-02, -5.0247e-03, -1.8029e-04, 8.6997e-05, -7.0514e-06, 1.8434e-07),
    15: (-6.5809, -8.4203e-02, 3.4891e-02, -8.3001e-03, 1.1666e-03, -9.6568e-05, 4.4002e-06, -8.6135e-08),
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
