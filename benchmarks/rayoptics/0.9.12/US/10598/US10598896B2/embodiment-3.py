"""US10598896B2/embodiment-3: miniature camera lens, 6 elements, 3.795 mm, f/2.13. RayOptics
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
EPD = 3.795 / 2.13
HALF_FIELD = 37.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.526, 0.23, (1.5352, 56.09)),
    (1.343, 0.04, None),
    (1.216, 0.903, (1.5445, 55.99)),
    (-3.795, 0.407, None),  # 5
    (-1.807, 0.509, (2.0018, 19.32)),
    (-4.095, 0.229, None),
    (-1.746, 0.315, (1.8513, 40.1)),
    (-1.955, 0.035, None),
    (2.381, 0.767, (1.5352, 56.09)),  # 10
    (-3.396, 0.583, None),
    (-2.371, 0.25, (1.5352, 56.09)),
    (2.619, 0.222, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-32.375, 3.3585e-02, -1.5417e-01, 4.21e-02, -1.3475e-02, -5.1966e-02, 1.7488e-01, -9.8606e-02),
    3: (-14.546, -1.9253e-01, 7.0772e-03, 4.141e-02, 3.4373e-02, -1.083e-01, 1.8773e-01, -8.9667e-02),
    4: (-9.365, -2.5604e-02, 7.0388e-03, 3.0833e-03, 7.0609e-02, -4.1197e-03, -5.4397e-02, 2.0521e-02),
    5: (-2.4928, -7.3103e-02, -1.3831e-03, -7.105e-03, -3.6786e-02, 6.857e-02, -3.4291e-02, 3.775e-03),
    6: (-2.5185, -2.2221e-01, 1.1619e-01, 5.4009e-02, -1.2766e-01, 1.8496e-02, 7.9456e-02, -4.5615e-02),
    7: (-10.827, -1.6674e-01, 1.5338e-01, -5.0452e-02, -7.6826e-03, 1.7292e-03, -5.8564e-04, 1.0507e-03),
    8: (0.28258, 9.9412e-02, -8.1444e-03, 2.1413e-02, -1.3178e-02, -3.0599e-03, 3.9545e-03, -1.0417e-03),
    9: (-4.8365, -2.5134e-02, 5.7099e-03, 2.5832e-03, -5.3606e-04, 1.4674e-03, 1.0616e-03, -6.2845e-04),
    10: (-0.66275, -7.4725e-02, 3.0278e-02, -1.3553e-02, 2.8822e-03, -2.7127e-04, 3.8311e-05, -1.3067e-05),
    11: (1.0505, 9.6169e-02, -3.1376e-02, 4.4985e-03, 1.1718e-04, -6.9022e-05, -1.1562e-05, 2.169e-06),
    12: (-7.3796, -6.7003e-02, 9.4123e-03, 1.7279e-03, -4.8632e-05, -3.6262e-05, -6.9149e-06, 9.8792e-07),
    13: (-13.409, -4.0739e-02, 8.3146e-03, -9.3281e-04, -1.4135e-06, 6.5939e-06, 6.9482e-07, -1.3192e-07),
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
