"""US11885932B2/embodiment-2: miniature camera lens, 5 elements, 3.995 mm, f/2.45. RayOptics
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
EPD = 3.995 / 2.45
HALF_FIELD = 36.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.172, None),  # 1: stop
    (1.563, 1.197, (1.5444, 55.82)),
    (7.578, 0.14, None),
    (-8.139, 0.2, (1.67, 19.39)),
    (45.274, 0.243, None),  # 5
    (8.474, 0.732, (1.67, 19.39)),
    (5.374, 0.188, None),
    (7.683, 0.595, (1.6359, 23.82)),
    (-5.865, 0.222, None),
    (3.599, 0.374, (1.6153, 25.94)),  # 10
    (1.398, 0.283, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.444, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.8351, -6.709e-02, -3.2457e-02, -3.1931e-01, 2.05e+00, -8.7444e+00, 2.17e+01, -3.217e+01, 2.6185e+01, -9.1826e+00),
    3: (67.094, -9.0149e-02, -7.934e-02, -3.2683e-01, 2.97e+00, -1.5716e+01, 4.9698e+01, -9.1674e+01, 9.1162e+01, -3.7835e+01),
    4: (3.1277, -1.1866e-02, -6.6326e-01, 6.3662e+00, -3.648e+01, 1.3189e+02, -3.0025e+02, 4.169e+02, -3.2178e+02, 1.0549e+02),
    5: (-99.0, 4.2693e-02, -2.9716e-01, 2.9676e+00, -1.2863e+01, 3.5567e+01, -6.2341e+01, 6.6813e+01, -3.9764e+01, 1.0004e+01),
    6: (-79.351, -3.9845e-02, -2.449e-02, 1.4617e-01, -2.3694e-01, 7.8598e-02, 2.265e-01, -3.4231e-01, 1.9531e-01, -4.0294e-02),
    7: (6.2889, -2.317e-02, -1.5759e-01, 3.2637e-01, -3.6152e-01, 2.5674e-01, -1.1915e-01, 3.4754e-02, -5.7657e-03, 4.145e-04),
    8: (-55.841, 8.1735e-02, -2.4827e-01, 2.484e-01, -1.323e-01, 2.6089e-02, 9.1862e-03, -6.3513e-03, 1.3342e-03, -9.9961e-05),
    9: (-19.977, 1.181e-01, -2.592e-01, 2.4141e-01, -1.4634e-01, 6.4123e-02, -2.0535e-02, 4.5106e-03, -5.8988e-04, 3.3722e-05),
    10: (-34.413, -1.4809e-01, -1.2692e-01, 1.8625e-01, -9.9375e-02, 3.1517e-02, -6.5576e-03, 8.906e-04, -7.206e-05, 2.6301e-06),
    11: (-4.1104, -2.0525e-01, 1.0954e-01, -4.3251e-02, 1.3609e-02, -3.3576e-03, 6.034e-04, -7.171e-05, 4.9774e-06, -1.5277e-07),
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
