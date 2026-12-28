"""US11947081B2/embodiment-3: miniature camera lens, 9 elements, 3.901 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 3.901 / 1.9
HALF_FIELD = 36.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3, None),  # 1: stop
    (1.836, 0.432, (1.5444, 55.82)),
    (37.141, 0.094, None),
    (-14.496, 0.185, (1.5444, 55.82)),
    (-17.593, 0.017, None),  # 5
    (3.991, 0.2, (1.64, 23.54)),
    (2.024, 0.327, None),
    (8.194, 0.386, (1.5444, 55.82)),
    (-35.616, 0.074, None),
    (-7.085, 0.22, (1.5444, 55.82)),  # 10
    (-6.249, 0.092, None),
    (-44.693, 0.322, (1.5444, 55.82)),
    (-36.506, 0.226, None),
    (-1.916, 0.2, (1.64, 23.54)),
    (-2.747, 0.012, None),  # 15
    (2.074, 0.863, (1.5444, 55.82)),
    (9.167, 0.641, None),
    (6.11, 0.251, (1.5346, 55.69)),
    (1.426, 0.25, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.113, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.12102, 9.9968e-05, 1.9154e-03, -1.2464e-02, 7.3057e-02, -1.8618e-01, 2.7875e-01, -2.5089e-01, 1.2814e-01, -2.9045e-02),
    3: (255.86, 1.7036e-02, -3.921e-02, 1.9021e-01, -5.071e-01, 7.7679e-01, -7.1087e-01, 3.8505e-01, -1.1646e-01, 1.5647e-02),
    4: (-700.0, 5.1681e-02, -1.7783e-01, 6.322e-01, -1.7908e+00, 3.0394e+00, -3.0352e+00, 1.7115e+00, -4.7484e-01, 4.3091e-02),
    5: (241.76, -6.0533e-02, 4.1421e-01, -1.4249e+00, 2.6356e+00, -2.867e+00, 1.9106e+00, -8.4213e-01, 2.9458e-01, -6.7356e-02),
    6: (-59.226, -1.2811e-01, 4.9358e-01, -1.3707e+00, 2.4028e+00, -2.2224e+00, 6.3973e-01, 5.5097e-01, -4.8316e-01, 1.0481e-01),
    7: (-16.329, 9.9416e-02, -1.7475e-01, 6.0926e-01, -1.5733e+00, 3.0018e+00, -3.7208e+00, 2.7696e+00, -1.1107e+00, 1.8425e-01),
    8: (-20.006, -4.5191e-02, -2.4131e-03, -5.107e-02, -4.0607e-02, 2.5001e-01, -4.633e-01, 5.6484e-01, -4.0924e-01, 1.275e-01),
    9: (700.0, -1.5365e-02, -2.3879e-01, 8.5754e-01, -1.4355e+00, 8.0547e-01, 5.958e-01, -1.1529e+00, 6.3518e-01, -1.2163e-01),
    10: (29.232, 1.0296e-01, -7.2423e-01, 2.3131e+00, -3.8582e+00, 3.4854e+00, -1.4918e+00, 1.9171e-02, 1.8993e-01, -3.9452e-02),
    11: (-200.46, 7.3845e-02, -7.8046e-01, 1.8204e+00, -2.3604e+00, 1.5127e+00, -3.9433e-02, -5.7699e-01, 3.2843e-01, -5.907e-02),
    12: (1144.6, 1.9161e-02, -4.3552e-01, 8.092e-01, -9.2361e-01, 5.0055e-01, -3.5163e-02, -7.1874e-02, 2.7172e-02, -3.2253e-03),
    13: (695.2, -2.4142e-01, 2.789e-01, -4.7448e-01, 8.0909e-01, -1.1028e+00, 9.7888e-01, -5.2126e-01, 1.5211e-01, -1.8664e-02),
    14: (0.2499, 7.714e-02, -2.7339e-01, 8.4172e-01, -1.4535e+00, 1.5823e+00, -1.0729e+00, 4.3655e-01, -9.7293e-02, 9.1036e-03),
    15: (-3.0331, -3.2269e-02, -8.1937e-02, 3.6546e-01, -6.9721e-01, 7.7982e-01, -5.1702e-01, 2e-01, -4.1841e-02, 3.6645e-03),
    16: (-13.007, -5.1821e-02, 4.2573e-02, -8.4477e-02, 7.878e-02, -4.4237e-02, 1.5882e-02, -3.6786e-03, 4.3825e-04, -8.5727e-06),
    17: (-121.44, 2.323e-02, -2.5669e-02, 1.0407e-02, -8.3021e-03, 6.7782e-03, -3.0693e-03, 7.6214e-04, -9.9235e-05, 5.3002e-06),
    18: (1.2618, -4.4541e-01, 3.8685e-01, -2.3428e-01, 9.3156e-02, -2.1629e-02, 2.4025e-03, 1.51e-05, -3.0684e-05, 2.1735e-06),
    19: (-7.4877, -1.9079e-01, 1.5812e-01, -8.6937e-02, 3.095e-02, -7.1621e-03, 1.0637e-03, -9.7044e-05, 4.9071e-06, -1.0445e-07),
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
