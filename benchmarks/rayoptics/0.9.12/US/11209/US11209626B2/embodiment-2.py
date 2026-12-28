"""US11209626B2/embodiment-2: miniature camera lens, 7 elements, 4.079 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 4.079 / 1.6
HALF_FIELD = 39.43

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.28, None),  # 1: stop
    (2.572, 0.4, (1.8099, 40.89)),
    (3.746, 0.164, None),
    (3.286, 0.674, (1.5473, 55.81)),
    (19.82, 0.06, None),  # 5
    (4.547, 0.234, (1.6464, 23.54)),
    (2.606, 0.352, None),
    (8.655, 0.486, (1.5473, 55.81)),
    (23.667, 0.152, None),
    (-3.807, 0.27, (1.6464, 23.54)),  # 10
    (-3.357, 0.08, None),
    (2.066, 0.438, (1.5473, 55.81)),
    (2.774, 0.446, None),
    (4.676, 0.632, (1.8099, 40.89)),
    (2.144, 0.559, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.143, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.12698, -2.816e-02, 3.9187e-02, -8.1393e-02, 1.002e-01, -6.8411e-02, 2.2034e-02, -1.7443e-04, -1.2165e-03, 6.3806e-05),
    3: (5.5638, -1.6163e-02, -2.8963e-02, 2.1382e-02, 3.0756e-03, -5.0859e-03, -1.3155e-03, 1.3968e-03, 1.1755e-03, -7.2554e-04),
    4: (-16.611, 6.3602e-02, -2.677e-02, 1.3338e-02, -2.2985e-02, 2.6216e-02, -6.0459e-03, -5.9692e-03, 3.4717e-03, -5.6433e-04),
    5: (118.41, -9.4953e-02, 1.0334e-01, -1.6397e-01, 1.2334e-01, -4.6554e-02, 1.0001e-02, -1.2931e-03, -1.8494e-05, 4.2785e-05),
    6: (2.6854, -2.0673e-01, 2.1617e-01, -2.9602e-01, 2.8415e-01, -1.4975e-01, 2.323e-02, 2.1857e-02, -1.265e-02, 2.0277e-03),
    7: (3.0143, -1.9555e-01, 2.6606e-01, -4.0465e-01, 4.6854e-01, -3.5487e-01, 1.4971e-01, -2.8082e-02, 1.2401e-03, -3.4303e-04),
    8: (-17.876, -7.3791e-02, 7.8598e-02, -7.4818e-02, 6.2151e-02, -1.5107e-02, -1.007e-02, -7.9721e-04, 6.0022e-03, -1.8496e-03),
    9: (-1000.0, -1.7226e-01, 1.1133e-01, -6.1518e-02, 2.4681e-02, 1.3243e-02, -1.6151e-02, 3.9559e-03, -3.4277e-04, 1.1294e-04),
    10: (2.5352, 2.9157e-02, -1.7384e-02, -7.1003e-02, 1.3193e-01, -7.7332e-02, 1.482e-02, 2.6155e-03, -1.9717e-03, 3.7694e-04),
    11: (0.95849, 5.7562e-02, -8.808e-02, 7.5873e-02, -3.5744e-02, 1.1751e-02, -1.9233e-03, 4.0995e-05, -8.4608e-05, 3.1236e-05),
    12: (-8.3602, 4.1946e-02, -9.2149e-02, 5.7396e-02, -2.991e-02, 6.8034e-03, -2.7564e-04, 4.462e-06, -2.6116e-05, 2.5958e-06),
    13: (-26.515, 5.4217e-02, -4.5572e-02, 8.2957e-03, -4.7619e-04, 2.9634e-05, -2.706e-06, -2.5865e-07, -5.0245e-08, 4.9095e-09),
    14: (0.88544, -2.0613e-01, 7.8938e-02, -1.4963e-02, 1.4091e-03, -3.6734e-05, -3.9297e-06, 3.1288e-07, 1.4108e-09, -1.6122e-09),
    15: (-0.60813, -1.8555e-01, 8.0776e-02, -2.7388e-02, 6.0927e-03, -8.31e-04, 6.5339e-05, -2.7989e-06, 7.7976e-08, -2.3389e-09),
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
