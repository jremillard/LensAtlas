"""US11966023B2/embodiment-3: miniature camera lens, 8 elements, 6.714 mm, f/2.48. RayOptics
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
EPD = 6.714 / 2.48
HALF_FIELD = 23.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.568, None),  # 1: stop
    (1.781, 1.15, (1.5439, 55.95)),
    (-5.073, 0.025, None),
    (-7.154, 0.21, (1.67, 19.39)),
    (-5.258, 0.045, None),  # 5
    (-14.352, 0.244, (1.6153, 25.94)),
    (1.419, 0.07, None),
    (2.282, 0.339, (1.67, 19.39)),
    (3.688, 0.37, None),
    (-200.912, 0.339, (1.5439, 55.95)),  # 10
    (66.733, 0.101, None),
    (-12.962, 0.311, (1.67, 19.39)),
    (-107.306, 0.487, None),
    (-17.006, 0.737, (1.67, 19.39)),
    (-9.665, 0.356, None),  # 15
    (-13.391, 0.788, (1.5439, 55.95)),
    (44.53, 0.081, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.85, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.14316, -2.6005e-03, -9.7205e-04, -2.8294e-04, 2.6164e-04, -1.2889e-03, 1.6935e-03, -1.2717e-03, 4.8476e-04, -8.0272e-05),
    3: (-65.936, 6.7939e-02, -1.8126e-01, 4.5489e-01, -7.4774e-01, 8.1063e-01, -5.7866e-01, 2.6236e-01, -6.8756e-02, 7.9613e-03),
    4: (0.20413, 1.0354e-01, -2.1476e-01, 5.3567e-01, -8.6991e-01, 9.3123e-01, -6.517e-01, 2.8888e-01, -7.4545e-02, 8.68e-03),
    5: (4.5221, 2.3741e-01, -4.5523e-01, 9.7575e-01, -1.7695e+00, 2.5029e+00, -2.5508e+00, 1.7313e+00, -6.9489e-01, 1.2393e-01),
    6: (69.984, 1.0954e-01, -2.2301e-01, 2.8246e-01, -2.6903e-01, 3.4481e-01, -5.1729e-01, 5.2104e-01, -2.8167e-01, 6.2547e-02),
    7: (-5.736, -7.9901e-03, 2.9878e-01, -1.1464e+00, 2.0964e+00, -2.2495e+00, 1.2794e+00, -1.9522e-01, -9.6278e-02, 1.83e-02),
    8: (-21.685, 2.1687e-01, -2.4821e-01, 5.2968e-01, -1.8715e+00, 4.2235e+00, -5.7973e+00, 4.627e+00, -1.9125e+00, 2.9256e-01),
    9: (-73.852, 2.4407e-01, -4.0971e-01, 1.2807e+00, -3.2683e+00, 6.2793e+00, -8.3446e+00, 7.0502e+00, -3.3728e+00, 6.9221e-01),
    10: (99.0, -1.52e-01, 2.1573e-02, -1.9056e-01, 5.8678e-01, -1.1025e+00, 1.4442e+00, -1.1495e+00, 4.8243e-01, -6.6249e-02),
    11: (-99.0, -1.5485e-01, 1.1452e-01, -2.438e-01, 3.4782e-01, -3.9677e-01, 4.6519e-01, -4.0405e-01, 1.9725e-01, -4.0035e-02),
    12: (88.521, 8.0983e-03, 1.5825e-01, -1.4283e-01, -1.0686e-01, 3.7188e-01, -3.89e-01, 2.144e-01, -6.2891e-02, 7.8001e-03),
    13: (99.0, 1.0881e-02, 8.6817e-02, -3.3583e-02, -4.8646e-02, 4.7905e-02, -8.0591e-03, -7.9788e-03, 4.2914e-03, -6.444e-04),
    14: (49.708, -5.06e-02, 2.3821e-04, 1.9682e-02, -2.4806e-02, 1.7503e-02, -8.5299e-03, 2.7053e-03, -4.7025e-04, 3.3206e-05),
    15: (15.014, -2.9443e-02, -9.3218e-03, 2.3821e-02, -2.0498e-02, 1.0096e-02, -3.2069e-03, 6.5845e-04, -7.8125e-05, 3.9807e-06),
    16: (13.176, -3.6357e-02, -1.4712e-03, 1.9631e-02, -1.3836e-02, 4.8058e-03, -9.1982e-04, 9.4247e-05, -4.3023e-06, 3.2754e-08),
    17: (-22.684, -3.8972e-02, 5.5709e-03, 1.2454e-03, -8.9854e-04, 1.492e-04, 9.0789e-06, -6.3524e-06, 8.4262e-07, -3.9676e-08),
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
