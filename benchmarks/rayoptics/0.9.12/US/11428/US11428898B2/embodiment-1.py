"""US11428898B2/embodiment-1: miniature camera lens, 6 elements, 3.326 mm, f/2.08. RayOptics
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
EPD = 3.326 / 2.08
HALF_FIELD = 44.475

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.08, None),  # 1: stop
    (2.143, 0.413, (1.5445, 55.99)),
    (95.932, 0.167, None),
    (-24.796, 0.426, (1.5445, 55.99)),
    (595.873, 0.065, None),  # 5
    (10.43, 0.212, (1.6613, 20.37)),
    (7.554, 0.268, None),
    (-3.697, 0.409, (1.5352, 56.09)),
    (-1.899, 0.162, None),
    (-0.781, 0.285, (1.6713, 19.24)),  # 10
    (-1.134, 0.03, None),
    (1.113, 0.927, (1.5352, 56.09)),
    (1.137, 1.05, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.9225, -6.1704e-02, -4.8182e-02, 9.1973e-02, -2.6037e-01, -3.095e-01, 1.2695e+00, -9.8642e-01),
    3: (-120.06, -6.4375e-02, 5.9342e-03, -1.5558e-01, 1.4364e-01, -1.4995e-01, 2.2948e-01, -2.5664e-01),
    4: (106.17, 6.0778e-03, -4.065e-02, 1.8208e-01, -2.2963e-01, -9.675e-01, 2.3889e+00, -1.671e+00),
    5: (-35.617, -5.5984e-02, -6.1482e-02, -1.645e-02, 1.6056e-01, -3.1925e-01, 3.8532e-02, 8.366e-02),
    6: (52.798, -1.6546e-01, -1.2108e-01, -4.7645e-02, 1.8177e-01, 7.7841e-02, -1.7382e-01, 8.1059e-02),
    7: (-1.3677, -5.5668e-02, -8.9587e-02, -9.0263e-03, 5.618e-02, 2.9349e-02, -4.8812e-02, 3.767e-02),
    8: (-11.872, -1.0362e-01, 3.7606e-02, -8.2882e-04, -5.8073e-02, -3.7961e-02, 7.8682e-02, -1.1063e-02),
    9: (1.3401, -1.0401e-01, 6.1553e-02, 1.9218e-02, 1.2953e-03, 7.7245e-03, 5.4033e-03, -1.1248e-03),
    10: (-5.4217, -9.9011e-03, -3.0761e-03, 1.048e-02, -1.0022e-03, -5.4055e-03, -2.4675e-03, 1.1008e-03),
    11: (-4.0271, 4.7635e-02, -1.5839e-02, -2.0539e-03, 1.6592e-04, 1.7871e-04, 3.866e-05, -1.8036e-06),
    12: (-7.5666, -6.669e-02, 1.0263e-02, 1.3017e-04, -4.5123e-05, -6.727e-06, -2.405e-06, 3.8862e-07),
    13: (-4.5159, -3.6805e-02, 6.9909e-03, -9.644e-04, 5.6903e-05, -1.4259e-07, -4.7197e-08, -7.7591e-09),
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
