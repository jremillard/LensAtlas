"""US11693218B2/embodiment-1: miniature camera lens, 8 elements, 6.179 mm, f/2.48. RayOptics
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
EPD = 6.179 / 2.48
HALF_FIELD = 23.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.518, None),  # 1: stop
    (1.679, 0.789, (1.5444, 55.82)),
    (-15.511, 0.03, None),
    (-15.233, 0.25, (1.67, 19.39)),
    (-198.87, 0.05, None),  # 5
    (36.839, 0.23, (1.6153, 25.94)),
    (5.257, 0.03, None),
    (5.04, 0.23, (1.67, 19.39)),
    (2.725, 0.357, None),
    (-3.038, 0.23, (1.5444, 55.82)),  # 10
    (-4.71, 0.03, None),
    (2.326, 0.266, (1.67, 19.39)),
    (3.066, 1.314, None),
    (-4.487, 0.485, (1.67, 19.39)),
    (-4.624, 0.222, None),  # 15
    (-2.727, 0.521, (1.5444, 55.82)),
    (-5.388, 0.2, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.524, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.062931, 4.7647e-04, -4.6966e-04, 6.2637e-03, -9.4852e-03, 4.7387e-03, 5.685e-03, -1.0157e-02, 5.7845e-03, -1.2658e-03),
    3: (68.435, 2.9199e-02, -1.1775e-01, 3.9445e-01, -6.4047e-01, 5.5521e-01, -2.3117e-01, 1.2367e-02, 2.2093e-02, -5.3084e-03),
    4: (-89.662, 7.1875e-02, -2.6819e-01, 6.5273e-01, -9.2178e-01, 7.0106e-01, -1.7682e-01, -1.1108e-01, 8.7662e-02, -1.7526e-02),
    5: (-200.0, 1.2724e-01, -6.3881e-01, 1.6199e+00, -2.1813e+00, 1.1503e+00, 7.8552e-01, -1.565e+00, 9.0298e-01, -1.8926e-01),
    6: (-179.59, 2.3037e-02, -4.4074e-01, 1.6752e+00, -2.8499e+00, 2.1423e+00, 9.1063e-02, -1.3593e+00, 9.2657e-01, -2.1061e-01),
    7: (-109.33, 7.4344e-02, -4.1258e-01, 9.3556e-01, -7.5212e-01, 1.9093e-01, -1.8648e+00, 4.4248e+00, -3.6784e+00, 1.0737e+00),
    8: (-89.614, 1.2328e-01, -6.115e-01, 8.1657e-01, 5.5696e-01, -1.6114e+00, -1.2979e+00, 5.2397e+00, -4.5766e+00, 1.3585e+00),
    9: (-1.5446, 2.4769e-02, -2.3578e-01, 3.2328e-01, 4.9686e-01, -8.2311e-01, -7.0568e-01, 2.6673e+00, -2.5435e+00, 8.3318e-01),
    10: (5.6181, 2.8975e-01, -6.1989e-01, 4.8227e-01, 8.2567e-01, -3.823e+00, 8.0546e+00, -1.0422e+01, 7.5692e+00, -2.3873e+00),
    11: (-29.642, 2.8625e-01, -6.0597e-01, 6.3843e-01, -2.5051e-01, -3.4098e-01, 4.5775e-01, -1.7334e-01, -2.1655e-02, 2.5837e-02),
    12: (-3.1627, -6.1862e-02, 1.663e-01, -1.7861e-01, 3.2413e-01, -5.0655e-01, 5.1034e-01, -3.1977e-01, 1.1627e-01, -1.8847e-02),
    13: (-5.0822, -1.3882e-01, 3.9263e-01, -6.6408e-01, 1.1609e+00, -1.5067e+00, 1.3871e+00, -8.7048e-01, 3.3064e-01, -5.6321e-02),
    14: (2.2788, -5.2209e-02, -3.6681e-02, 7.3786e-02, -7.6585e-02, 5.0145e-02, -2.1219e-02, 6.5243e-03, -1.442e-03, 1.601e-04),
    15: (1.6602, 3.2693e-02, -1.7264e-01, 2.3701e-01, -1.8982e-01, 9.7046e-02, -3.2304e-02, 6.9032e-03, -8.7317e-04, 5.006e-05),
    16: (-3.5835, 1.2533e-01, -3.432e-01, 4.2086e-01, -3.1336e-01, 1.4957e-01, -4.6281e-02, 8.9845e-03, -9.8884e-04, 4.6773e-05),
    17: (-78.952, 8.5397e-03, -8.677e-02, 9.3487e-02, -5.8742e-02, 2.3628e-02, -6.2241e-03, 1.0448e-03, -1.0208e-04, 4.4537e-06),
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
