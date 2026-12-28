"""US11333854B2/table-5: miniature camera lens, 7 elements, 4.402 mm, f/1.44. RayOptics 0.9.12.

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
EPD = 4.402 / 1.44
HALF_FIELD = 40.805

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.582, None),  # 1: stop
    (2.109, 1.099, (1.5806, 60.08)),
    (10.422, 0.038, None),
    (23.609, 0.22, (1.661, 20.53)),
    (6.419, 0.455, None),  # 5
    (-18.251, 0.292, (1.661, 20.53)),
    (-15.177, 0.068, None),
    (5.455, 0.419, (1.5444, 55.82)),
    (4.934, 0.357, None),
    (-13.96, 0.503, (1.5444, 55.82)),  # 10
    (-1.308, 0.044, None),
    (-10.41, 0.357, (1.661, 20.53)),
    (8.523, 0.427, None),
    (-3.814, 0.327, (1.5444, 55.82)),
    (3.637, 0.625, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.129, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.39959, 3.0848e-03, 1.0432e-02, -1.758e-02, 1.2276e-02, -4.3987e-03, 7.5584e-04, -7.402e-05, 0.0),
    3: (-82.006, 1.2984e-01, -3.6397e-01, 4.3e-01, -2.8538e-01, 1.0927e-01, -2.3083e-02, 2.1131e-03, 0.0),
    4: (-35.955, 1.7242e-01, -4.0782e-01, 5.1063e-01, -3.8127e-01, 1.8139e-01, -5.1266e-02, 6.4433e-03, 0.0),
    5: (5.1236, 9.9137e-02, -1.813e-01, 3.4465e-01, -4.5968e-01, 3.8552e-01, -1.7108e-01, 3.056e-02, 0.0),
    6: (169.9, 1.1851e-01, -3.7122e-01, 6.2389e-01, -6.6672e-01, 3.9663e-01, -1.1848e-01, 1.4082e-02, 0.0),
    7: (66.229, 2.5166e-01, -8.609e-01, 1.5327e+00, -1.6248e+00, 9.8458e-01, -3.1996e-01, 4.7705e-02, -1.8687e-03),
    8: (0.0, 9.7026e-02, -5.98e-01, 1.0297e+00, -9.654e-01, 5.0055e-01, -1.3204e-01, 1.3646e-02, 0.0),
    9: (0.0, -6.7254e-02, 9.2537e-02, -2.7277e-01, 3.6424e-01, -2.7076e-01, 1.1359e-01, -2.4767e-02, 2.1661e-03),
    10: (-1000.1, -3.7941e-02, 2.2056e-01, -2.8339e-01, 1.934e-01, -7.7363e-02, 1.6352e-02, -1.4036e-03, 0.0),
    11: (-9.1464, -1.3325e-01, 4.0348e-01, -5.2669e-01, 4.111e-01, -1.9818e-01, 5.6399e-02, -8.6387e-03, 5.4856e-04),
    12: (-1112.6, 5.8609e-02, 2.988e-03, -8.8264e-02, 7.1807e-02, -3.1792e-02, 8.1915e-03, -1.103e-03, 5.9338e-05),
    13: (-116.55, -4.1526e-02, 7.5574e-02, -7.9701e-02, 3.6946e-02, -9.4192e-03, 1.3526e-03, -9.9242e-05, 2.747e-06),
    14: (0.013165, -8.4922e-02, 2.4042e-02, 5.3707e-03, -4.4435e-03, 1.182e-03, -1.6515e-04, 1.2073e-05, -3.6432e-07),
    15: (-4.2969, -1.1274e-01, 4.3025e-02, -1.1566e-02, 2.4098e-03, -3.7269e-04, 3.7281e-05, -2.0514e-06, 4.6368e-08),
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
