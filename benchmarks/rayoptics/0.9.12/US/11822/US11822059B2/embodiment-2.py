"""US11822059B2/embodiment-2: miniature camera lens, 9 elements, 5.586 mm, f/1.92. RayOptics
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
EPD = 5.586 / 1.92
HALF_FIELD = 37.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.236, None),  # 1: stop
    (3.937, 0.268, (1.5444, 55.82)),
    (5.021, 0.02, None),
    (3.929, 0.383, (1.5444, 55.82)),
    (6.066, 0.1, None),  # 5
    (3.512, 0.223, (1.67, 19.39)),
    (3.801, 0.364, None),
    (11.385, 0.2, (1.67, 19.39)),
    (5.622, 0.025, None),
    (8.658, 0.598, (1.5346, 55.69)),  # 10
    (-16.799, 0.097, None),
    (-18.434, 0.432, (1.5346, 55.69)),
    (-11.869, 0.579, None),
    (4.522, 0.41, (1.5872, 28.3)),
    (2.832, 0.218, None),  # 15
    (2.166, 0.691, (1.5444, 55.82)),
    (8.409, 1.121, None),
    (-8.702, 0.491, (1.5346, 55.69)),
    (3.295, 0.214, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.556, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.62312, -3.3119e-04, -4.2822e-03, -5.83e-03, 1.9814e-02, -2.2384e-02, 1.3619e-02, -4.821e-03, 9.281e-04, -7.6137e-05),
    3: (-2.0643, 1.5174e-02, -2.0586e-02, 2.5747e-02, -3.1713e-02, 2.3587e-02, -8.6506e-03, 1.1674e-03, 0.0, 0.0),
    4: (2.4782, -1.8498e-03, 1.4551e-02, -1.4896e-02, -5.5229e-03, 1.1591e-02, -4.2608e-03, 4.445e-04, 0.0, 0.0),
    5: (10.765, -9.9822e-02, 1.7617e-01, -2.1124e-01, 1.4743e-01, -6.0921e-02, 1.5069e-02, -1.7569e-03, 0.0, 0.0),
    6: (-11.701, -7.9756e-02, 1.6566e-01, -1.8918e-01, 1.1579e-01, -3.2233e-02, 1.7809e-03, 5.0236e-04, 0.0, 0.0),
    7: (-5.3866, -4.2237e-02, 6.6556e-02, -6.6664e-02, 2.5233e-02, 7.7344e-03, -8.0819e-03, 1.5128e-03, 0.0, 0.0),
    8: (36.381, -2.3552e-02, -5.0089e-02, 8.1171e-02, -1.1379e-01, 1.0402e-01, -5.7604e-02, 1.9128e-02, -3.668e-03, 3.198e-04),
    9: (6.1125, 8.7802e-02, -2.807e-01, 3.5966e-01, -3.1194e-01, 1.9358e-01, -8.4227e-02, 2.3995e-02, -3.9608e-03, 2.8459e-04),
    10: (17.635, 1.2451e-01, -3.0128e-01, 3.5261e-01, -2.4985e-01, 1.1415e-01, -3.5113e-02, 7.3812e-03, -9.9117e-04, 6.394e-05),
    11: (72.758, 2.9562e-02, -8.2155e-02, 7.3926e-02, -2.9457e-02, 3.5143e-03, 6.4133e-04, -1.4121e-04, 0.0, 0.0),
    12: (97.676, 2.8341e-02, -7.5211e-02, 6.6986e-02, -2.7026e-02, 4.5396e-03, -6.1324e-05, -3.9521e-05, 0.0, 0.0),
    13: (37.703, -2.4574e-02, -2.1138e-03, -1.3128e-03, 6.5093e-03, -5.9232e-03, 3.0368e-03, -9.1741e-04, 1.4875e-04, -9.6587e-06),
    14: (-17.308, -4.8436e-02, 4.7941e-02, -3.6599e-02, 1.7726e-02, -6.0697e-03, 1.4438e-03, -2.2123e-04, 1.9421e-05, -7.8163e-07),
    15: (-4.3228, -1.4972e-01, 1.1774e-01, -7.1135e-02, 3.0665e-02, -9.4581e-03, 1.9675e-03, -2.4584e-04, 1.4936e-05, -2.1935e-07),
    16: (-5.4057, -4.2034e-02, 6.8447e-03, 2.4912e-03, -6.1797e-03, 4.3205e-03, -1.7029e-03, 3.9211e-04, -4.9354e-05, 2.6362e-06),
    17: (-73.167, 4.1104e-02, -3.5953e-02, 1.5797e-02, -4.6858e-03, 9.6019e-04, -1.3212e-04, 1.1532e-05, -5.7254e-07, 1.2223e-08),
    18: (4.2666, -6.5059e-02, 1.1002e-02, 2.1347e-03, -2.1684e-03, 8.0133e-04, -1.5903e-04, 1.7505e-05, -1.01e-06, 2.3889e-08),
    19: (-6.0471, -5.3061e-02, 1.6205e-02, -3.6898e-03, 5.8968e-04, -6.3701e-05, 4.4271e-06, -1.8463e-07, 4.0431e-09, -3.325e-11),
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
