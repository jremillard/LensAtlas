"""US11378777B2/embodiment-1: miniature camera lens, 6 elements, 3.638 mm, f/2.04. RayOptics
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
EPD = 3.638 / 2.04
HALF_FIELD = 41.525

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (5.817, 0.268, (1.5449, 55.93)),
    (21.123, 0.027, None),
    (1.801, 0.25, (1.651, 21.51)),
    (1.676, 0.09, None),  # 5
    (4.177, 0.25, (1.6713, 19.24)),
    (2.535, 0.054, None),
    (3.384, 0.58, (1.5439, 55.95)),
    (-6.145, 0.95, None),
    (-8.972, 0.592, (1.5449, 55.93)),  # 10
    (-1.161, 0.374, None),
    (-7.507, 0.429, (1.5449, 55.93)),
    (1.346, 0.909, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 6.5369e-02, 1.484e-01, -2.7331e-01, -6.0509e-01, 2.8454e+00, -3.5449e+00, 1.5092e+00),
    3: (0.0, 9.1462e-02, -5.7479e-02, -2.5044e-01, 1.7992e+00, -3.8939e+00, 3.7661e+00, -1.3637e+00),
    4: (-0.064481, -1.386e-01, -8.5614e-02, 7.4193e-02, -6.1191e-02, -9.5849e-02, 1.5053e-01, -1.0578e-01),
    5: (-0.012658, -1.232e-01, -3.3249e-02, -3.2026e-02, 1.9728e-02, -4.0303e-03, -9.1683e-03, -2.54e-03),
    6: (-0.86026, 8.1455e-03, -3.8714e-03, 1.3259e-02, -1.2033e-03, -5.0453e-03, -1.4146e-03, -8.511e-04),
    7: (-0.0050601, -3.2827e-02, 1.0514e-02, -8.3891e-04, 1.961e-03, 2.3076e-03, -1.0717e-03, -2.3399e-03),
    8: (0.0, -5.1802e-03, 6.0032e-03, 2.3083e-03, 3.4377e-03, 8.5416e-04, -2.3256e-03, 7.7128e-04),
    9: (0.0, -2.1151e-02, -4.905e-03, -5.8755e-03, 5.5475e-03, 2.1402e-03, 1.9017e-03, 1.6961e-04),
    10: (0.0, -3.3016e-02, 4.7499e-03, 1.2026e-03, -8.0514e-04, -3.675e-04, -2.657e-05, 6.3537e-06),
    11: (-3.6441, -4.3416e-02, 1.7843e-02, 1.4681e-03, -2.2173e-04, -5.9177e-05, -7.2324e-06, -1.5977e-06),
    12: (0.0, -9.2335e-03, -1.5072e-03, 1.1892e-03, -2.0199e-05, -1.6786e-05, -2.0187e-06, 3.7863e-07),
    13: (-6.857, -2.4497e-02, 3.6319e-03, -3.4035e-04, 3.735e-07, 2.2276e-06, -6.1466e-08, -9.0795e-09),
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
