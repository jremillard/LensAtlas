"""US10816770B2/embodiment-2: miniature camera lens, 6 elements, 3.618 mm, f/2.05. RayOptics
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
EPD = 3.618 / 2.05
HALF_FIELD = 39.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.755, 0.215, (1.9229, 18.9)),
    (1.396, 0.035, None),
    (1.377, 0.543, (1.5445, 55.99)),
    (8.552, 0.18, None),  # 5
    (3.015, 0.22, (1.6613, 20.37)),
    (2.954, 0.342, None),
    (-4.552, 0.363, (1.755, 52.32)),
    (-2.442, 0.36, None),
    (-0.916, 0.313, (1.6713, 19.24)),  # 10
    (-1.178, 0.035, None),
    (1.91, 0.959, (1.5352, 56.09)),
    (1.356, 0.827, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.39404, -1.079e-01, 2.3875e-02, -4.1259e-02, -2.5507e-02, -3.1932e-03, 8.8745e-02, -5.854e-02),
    3: (-2.857, -1.5509e-01, 1.6866e-01, -7.824e-02, -2.687e-01, 1.2953e-01, 3.953e-01, -3.1554e-01),
    4: (0.58994, -2.5765e-01, 3.0721e-01, -2.1883e-01, -1.679e-01, 1.4852e-01, 1.9535e-01, -2.1434e-01),
    5: (-50.0, -1.0821e-01, 6.5991e-02, -3.9488e-02, -3.063e-02, 3.5594e-02, -5.0062e-02, 3.1842e-02),
    6: (-5.0154, -2.0234e-01, -5.5099e-02, -1.2994e-02, 9.4744e-02, 1.1084e-02, -1.3473e-01, 1.4658e-01),
    7: (-2.9279, -1.039e-01, -7.1767e-02, 7.0802e-02, 1.0343e-01, -7.7926e-02, -1.0175e-01, 1.2504e-01),
    8: (0.0, -1.0281e-01, 1.6022e-02, 1.8823e-02, -7.7228e-03, 6.837e-03, 1.3392e-02, -3.3506e-02),
    9: (2.4588, -8.6293e-02, 4.0816e-02, 1.682e-02, 2.1155e-03, 3.2082e-03, 1.7042e-03, -2.5415e-03),
    10: (-4.2581, -6.9417e-02, 4.2967e-03, -2.7214e-04, -1.8404e-03, -1.7948e-03, -8.4028e-04, 1.1101e-03),
    11: (-3.3973, 9.4616e-03, -2.5388e-02, 1.32e-03, 1.362e-03, 3.9172e-04, 1.2217e-04, -1.0754e-04),
    12: (-13.309, -1.0628e-01, 1.7274e-02, 2.1148e-04, -4.4407e-05, 8.2368e-06, -4.9793e-06, -1.5333e-07),
    13: (-5.9843, -4.258e-02, 8.3964e-03, -1.2393e-03, 7.2431e-05, -2.8774e-06, 1.8696e-07, 1.5096e-08),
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
