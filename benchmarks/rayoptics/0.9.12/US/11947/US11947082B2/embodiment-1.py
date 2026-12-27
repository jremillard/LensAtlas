"""US11947082B2/embodiment-1: miniature camera lens, 9 elements, 6.325 mm, f/1.69. RayOptics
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
EPD = 6.325 / 1.69
HALF_FIELD = 43.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.486, None),  # 1: stop
    (3.301, 0.698, (1.5438, 56.03)),
    (4.706, 0.166, None),
    (13.598, 0.314, (1.5661, 37.71)),
    (-74.141, 0.098, None),  # 5
    (5.584, 0.644, (1.67, 19.39)),
    (4.406, 0.453, None),
    (49.635, 0.842, (1.5438, 56.03)),
    (-3.899, 0.033, None),
    (-4.292, 0.393, (1.5438, 56.03)),  # 10
    (-3.184, 0.031, None),
    (-7.71, 0.281, (1.661, 20.53)),
    (27.523, 0.525, None),
    (-5.123, 0.506, (1.67, 19.39)),
    (-6.024, 0.201, None),  # 15
    (3.512, 0.814, (1.67, 19.39)),
    (4.764, 1.177, None),
    (46.031, 0.642, (1.5438, 56.03)),
    (3.185, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.14, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.44375, -2.2092e-03, -8.3345e-05, -6.5538e-04, 9.6767e-04, -7.9226e-04, 3.5816e-04, -9.2772e-05, 1.2783e-05, -7.3183e-07),
    3: (-7.0098, -5.999e-03, -2.6669e-03, 5.3262e-05, 2.3699e-04, 6.2703e-06, -4.5318e-05, 1.5342e-05, -2.1458e-06, 9.9095e-08),
    4: (41.637, -9.9151e-03, -1.4661e-03, 1.6146e-03, -5.5117e-04, 3.8131e-04, -2.2178e-04, 6.4337e-05, -8.7708e-06, 4.7224e-07),
    5: (-156.48, -9.9374e-04, 2.3429e-03, -2.2085e-03, 3.8825e-03, -3.1834e-03, 1.4799e-03, -4.1805e-04, 6.6972e-05, -4.4987e-06),
    6: (-2.7944, -1.1904e-02, 2.8748e-04, 7.3291e-04, -1.1921e-03, 7.4953e-04, -2.6049e-04, 3.9456e-05, 2.3622e-06, -9.3665e-07),
    7: (3.0881, -1.7668e-02, -5.221e-04, 6.562e-04, -1.0415e-03, 6.6843e-04, -2.658e-04, 6.7485e-05, -1.0426e-05, 8.6187e-07),
    8: (203.73, -6.7459e-03, -7.2346e-03, 1.5642e-02, -2.015e-02, 1.5148e-02, -7.1191e-03, 2.0531e-03, -3.3396e-04, 2.3554e-05),
    9: (-0.18406, -7.9936e-02, 1.3709e-01, -1.3279e-01, 7.9844e-02, -3.2072e-02, 8.6865e-03, -1.5286e-03, 1.5722e-04, -7.158e-06),
    10: (1.0899, -8.4191e-02, 1.3738e-01, -1.3276e-01, 7.9856e-02, -3.2067e-02, 8.6873e-03, -1.5282e-03, 1.5732e-04, -7.1568e-06),
    11: (0.14807, -7.8179e-02, 1.373e-01, -1.3281e-01, 7.9847e-02, -3.2068e-02, 8.6875e-03, -1.5282e-03, 1.573e-04, -7.1585e-06),
    12: (-5.3247, -1.1555e-01, 1.7149e-01, -1.548e-01, 8.6468e-02, -3.1891e-02, 7.829e-03, -1.2301e-03, 1.109e-04, -4.2976e-06),
    13: (-203.81, -5.24e-02, 5.517e-02, -4.1213e-02, 1.837e-02, -5.2913e-03, 9.8144e-04, -1.1087e-04, 6.6437e-06, -1.4412e-07),
    14: (-2.0482, 2.7016e-02, -1.3333e-02, 5.788e-03, -2.3385e-03, 6.3942e-04, -1.0325e-04, 9.4619e-06, -4.5962e-07, 9.4231e-09),
    15: (-6.1789, -4.0033e-03, -3.2027e-03, 2.4726e-03, -1.1097e-03, 3.3668e-04, -5.9256e-05, 5.8222e-06, -2.9918e-07, 6.2992e-09),
    16: (-0.4112, -3.7055e-02, 9.1452e-03, -3.6932e-03, 9.6872e-04, -1.5539e-04, 1.5256e-05, -8.9045e-07, 2.8372e-08, -3.8085e-10),
    17: (-19.26, 5.3121e-03, -3.3129e-03, 1.6519e-04, 7.9974e-05, -2.0304e-05, 2.3057e-06, -1.4357e-07, 4.7314e-09, -6.4524e-11),
    18: (78.331, -6.3975e-02, 1.7742e-02, -3.572e-03, 4.7792e-04, -4.0909e-05, 2.2364e-06, -7.6033e-08, 1.4704e-09, -1.2397e-11),
    19: (-0.68828, -5.7098e-02, 1.3469e-02, -2.3004e-03, 2.5237e-04, -1.7631e-05, 7.8173e-07, -2.1355e-08, 3.2861e-10, -2.1849e-12),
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
