"""US11262535B2/embodiment-2: miniature camera lens, 6 elements, 3.635 mm, f/1.79. RayOptics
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
EPD = 3.635 / 1.79
HALF_FIELD = 38.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.252, None),  # 1: stop
    (2.024, 0.603, (1.5444, 55.82)),
    (2.853, 0.282, None),
    (35.922, 0.227, (1.67, 19.39)),
    (3.592, 0.037, None),  # 5
    (2.737, 0.703, (1.5444, 55.82)),
    (-6.423, 0.095, None),
    (1.992, 0.344, (1.615, 25.92)),
    (2.465, 0.666, None),
    (4.248, 0.727, (1.5444, 55.82)),  # 10
    (4.925, 0.564, None),
    (2.535, 0.293, (1.5346, 55.69)),
    (1.307, 0.414, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.003, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.094762, -8.1643e-03, 1.6853e-02, -4.9027e-02, 7.4021e-02, -4.7869e-02, -7.3255e-03, 3.0013e-02, -1.5318e-02, 2.433e-03),
    3: (4.3109, -3.171e-02, -1.061e-01, 6.0814e-01, -2.2908e+00, 4.9997e+00, -6.5734e+00, 5.0861e+00, -2.1158e+00, 3.6301e-01),
    4: (0.29504, -1.1499e-01, 1.181e-01, -3.4159e-01, 5.7574e-01, -6.3593e-01, 4.31e-01, -1.5986e-01, 2.8252e-02, -1.6877e-03),
    5: (1.8957, -2.8161e-01, 6.9475e-01, -1.8849e+00, 3.968e+00, -6.0786e+00, 6.4014e+00, -4.3387e+00, 1.6946e+00, -2.8887e-01),
    6: (2.9201, -2.7995e-01, 6.5768e-01, -1.7145e+00, 3.3881e+00, -4.8381e+00, 4.6851e+00, -2.8958e+00, 1.0243e+00, -1.5664e-01),
    7: (21.619, -2.9277e-01, 4.4329e-01, -4.3311e-01, 4.1229e-02, 5.2899e-01, -7.7839e-01, 5.5045e-01, -2.0343e-01, 3.165e-02),
    8: (-0.20315, -2.1885e-01, 3.2779e-01, -3.6087e-01, 2.9536e-01, -1.8213e-01, 8.0673e-02, -2.3834e-02, 4.1929e-03, -3.3371e-04),
    9: (0.46254, 1.565e-02, -1.0129e-01, 2.1728e-01, -2.5138e-01, 1.7824e-01, -8.1061e-02, 2.3022e-02, -3.6701e-03, 2.4461e-04),
    10: (-53.471, 6.618e-02, -1.3021e-01, 1.2167e-01, -8.8851e-02, 4.3315e-02, -1.3313e-02, 2.3743e-03, -2.2113e-04, 8.2837e-06),
    11: (1.8421, 2.9857e-02, -4.3203e-02, 2.4946e-02, -1.0606e-02, 3.1441e-03, -6.038e-04, 6.9072e-05, -4.1087e-06, 8.9104e-08),
    12: (-0.63956, -2.2741e-01, 7.5548e-02, -4.3575e-03, -4.4255e-03, 1.6034e-03, -2.7081e-04, 2.5591e-05, -1.2997e-06, 2.7644e-08),
    13: (-0.89068, -2.5083e-01, 1.1335e-01, -3.8993e-02, 9.4748e-03, -1.5852e-03, 1.7546e-04, -1.2066e-05, 4.6132e-07, -7.4464e-09),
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
