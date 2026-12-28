"""US10871633B2/embodiment-2: miniature camera lens, 6 elements, 3.397 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.397 / 2.1
HALF_FIELD = 41.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.437, 0.21, (1.651, 21.523)),
    (1.166, 0.11, None),
    (2.097, 0.34, (1.804, 46.57)),
    (4.308, 0.11, None),  # 5
    (2.612, 0.388, (1.553, 71.685)),
    (17.61, 0.362, None),
    (-5.085, 0.476, (1.535, 56.093)),
    (-2.324, 0.292, None),
    (-0.743, 0.302, (1.661, 20.373)),  # 10
    (-1.096, 0.03, None),
    (1.613, 0.921, (1.535, 56.093)),
    (1.556, 0.797, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.1435, -1.2788e-01, 1.0397e-01, -2.0761e-01, -3.633e-02, 1.7716e-01, 1.5571e-01, -2.0944e-01),
    3: (-2.0619, -1.0892e-01, 2.409e-01, -1.843e-01, -3.7397e-01, 1.8742e-01, 6.4087e-01, -5.3196e-01),
    4: (2.7546, -1.3157e-01, 2.2027e-01, -9.5046e-02, -1.1535e-01, -6.0617e-02, -2.8451e-02, 5.1145e-02),
    5: (-115.11, 2.7149e-03, -1.2564e-02, 1.3891e-01, 2.9834e-02, -2.8955e-01, -2.6618e-01, 3.6067e-01),
    6: (0.68957, -1.5365e-01, 1.8197e-01, -1.2433e-01, -3.1487e-02, -3.2899e-02, -1.2279e-02, -9.8805e-02),
    7: (76.906, -9.1314e-02, -4.914e-02, -3.4212e-02, -1.3905e-02, -3.7397e-02, -5.2245e-03, -1.8556e-02),
    8: (26.494, -1.4705e-01, -7.2369e-02, -4.0635e-02, -4.1387e-02, 4.1374e-02, 6.7307e-02, -1.2122e-02),
    9: (2.3162, -6.7045e-02, 5.2475e-03, -2.7077e-03, 1.8005e-03, 3.4748e-02, 2.6933e-02, -3.254e-02),
    10: (-3.466, -5.0792e-02, -5.1151e-03, -7.2039e-03, 1.4971e-02, 7.584e-03, -5.4778e-03, -5.1975e-03),
    11: (-3.3032, -7.875e-03, -1.1246e-02, 5.5736e-03, 1.3493e-03, 4.3419e-04, 5.1179e-04, -1.0318e-04),
    12: (-11.08, -1.1542e-01, 1.6151e-02, 1.1607e-03, 8.7626e-05, -2.3159e-05, -1.8801e-05, 2.3268e-06),
    13: (-4.8187, -5.8614e-02, 1.3951e-02, -2.3871e-03, 1.6318e-04, 2.09e-06, -7.4281e-07, -1.4942e-08),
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
