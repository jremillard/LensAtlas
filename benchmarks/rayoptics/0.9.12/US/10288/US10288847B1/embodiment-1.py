"""US10288847B1/embodiment-1: miniature camera lens, 6 elements, 3.785 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.785 / 2.1
HALF_FIELD = 38.235

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (2.3082, 0.23, (1.7225, 29.23)),
    (1.7189, 0.03, None),
    (1.8506, 0.54, (1.5445, 55.99)),
    (-8.2196, 0.684, None),  # 5
    (-5.7085, 0.313, (1.6713, 19.24)),
    (125.5667, 0.212, None),
    (-2.5372, 0.669, (1.5449, 55.93)),
    (-1.722, 0.03, None),
    (3.3724, 0.598, (1.5352, 56.09)),  # 10
    (-9.5927, 0.729, None),
    (-1.9901, 0.23, (1.5352, 56.09)),
    (4.2835, 0.141, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.8576, -5.9269e-02, -3.1631e-02, 2.0074e-02, -1.1129e-01, 2.3073e-01, -2.2163e-01, 8.2067e-02),
    3: (-3.2738, -2.1613e-02, 6.4955e-03, -2.3133e-01, 3.8992e-01, -3.6623e-01, 1.6449e-01, -2.2873e-02),
    4: (-5.312, 1.0864e-01, 1.52e-02, -1.1855e-01, 1.7805e-01, -6.8567e-02, -1.6167e-02, 9.868e-03),
    5: (-63.194, -3.4057e-02, 1.6882e-03, 1.2363e-01, -1.907e-01, 3.1889e-01, -2.4761e-01, 5.7949e-02),
    6: (27.812, -1.8396e-01, -1.1542e-03, 8.0828e-02, -3.4957e-02, -1.9694e-02, 3.6266e-02, -2.3171e-02),
    7: (-72.143, -1.4007e-01, 1.2474e-02, 1.9226e-02, 3.0785e-03, 4.5635e-04, -5.1448e-03, 1.3026e-03),
    8: (2.6744, 8.6698e-02, -6.1543e-02, 1.4519e-02, 8.6636e-03, -1.2785e-03, -2.877e-03, 1.8669e-03),
    9: (-3.7688, -8.1249e-02, 2.0946e-02, -5.4172e-03, -2.0584e-03, -5.3608e-04, 9.6625e-05, 2.2263e-04),
    10: (2.1281, -4.4276e-02, 3.3929e-03, -2.6664e-03, -6.835e-04, 1.2293e-04, 5.4855e-05, -1.1458e-05),
    11: (21.638, 1.0208e-02, -9.8242e-03, 2.3907e-04, 2.1096e-04, 3.1446e-05, 4.3104e-06, 1.1489e-06),
    12: (-1.0607, -4.5323e-02, 9.0626e-03, 1.3609e-03, -4.2904e-05, -2.1219e-05, -2.7337e-06, 4.0223e-07),
    13: (-5.9966, -5.197e-02, 1.352e-02, -1.6023e-03, 5.768e-06, 9.0369e-06, 5.9301e-07, -1.1742e-07),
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
