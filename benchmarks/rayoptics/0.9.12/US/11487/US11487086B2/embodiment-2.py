"""US11487086B2/embodiment-2: miniature camera lens, 8 elements, 7.794 mm, f/1.95. RayOptics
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
EPD = 7.794 / 1.95
HALF_FIELD = 39.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.58, None),  # 1: stop
    (3.358, 0.512, (1.545, 55.81)),
    (4.355, 0.467, None),
    (8.125, 0.289, (1.6701, 19.39)),
    (7.139, 0.091, None),  # 5
    (7.416, 0.814, (1.551, 45)),
    (-8.628, 0.153, None),
    (19.881, 0.447, (1.6701, 19.39)),
    (6.626, 1.025, None),
    (28.648, 0.344, (1.6501, 21.44)),  # 10
    (22.919, 0.573, None),
    (12.535, 0.565, (1.5843, 28.25)),
    (4.376, 0.244, None),
    (2.218, 0.774, (1.551, 45)),
    (5.963, 1.952, None),  # 15
    (-4.334, 0.55, (1.545, 55.81)),
    (16.912, 0.375, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.192, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.53454, 4.6189e-04, -4.5936e-04, -9.0261e-05, 3.1403e-04, -2.8856e-04, 1.3549e-04, -3.7138e-05, 5.6209e-06, -3.6254e-07),
    3: (-0.015964, -2.2257e-03, -1.4276e-03, -4.2703e-05, 9.9952e-04, -1.0646e-03, 5.6151e-04, -1.6828e-04, 2.7597e-05, -1.9099e-06),
    4: (10.163, -1.6829e-02, -6.5646e-03, 3.8233e-03, -2.4204e-04, -7.7419e-04, 4.4139e-04, -1.137e-04, 1.5129e-05, -8.7065e-07),
    5: (-78.648, 1.9217e-02, -3.6096e-02, 2.6698e-02, -1.1734e-02, 3.138e-03, -5.1193e-04, 5.9011e-05, -6.4622e-06, 4.5823e-07),
    6: (11.605, 1.2122e-03, -1.3633e-02, 6.9597e-03, 1.1316e-03, -3.2016e-03, 1.6727e-03, -4.351e-04, 5.9064e-05, -3.3867e-06),
    7: (5.2093, -3.3436e-03, -4.1406e-03, 4.3591e-03, -2.5053e-03, 9.1686e-04, -2.3233e-04, 4.0933e-05, -4.3676e-06, 1.9756e-07),
    8: (29.084, -2.8602e-03, -3.8472e-03, 4.3658e-03, -2.2522e-03, 6.1663e-04, -6.7903e-05, -5.1536e-06, 1.9365e-06, -1.3294e-07),
    9: (3.1056, -7.1138e-04, -2.0281e-03, 2.033e-03, -1.0062e-03, 2.7046e-04, -3.3581e-05, -1.5023e-07, 4.4964e-07, -3.1888e-08),
    10: (-1115.1, 5.3363e-03, -1.4724e-02, 7.4701e-03, -2.5922e-03, 6.3179e-04, -1.1295e-04, 1.4404e-05, -1.1949e-06, 4.7497e-08),
    11: (-134.7, 9.7032e-03, -1.8611e-02, 9.3397e-03, -3.4086e-03, 9.1631e-04, -1.7781e-04, 2.3279e-05, -1.8259e-06, 6.4456e-08),
    12: (-56.231, 1.1484e-02, -3.7192e-03, 8.6616e-04, -2.066e-04, 3.8361e-05, -5.11e-06, 4.4758e-07, -2.2591e-08, 4.8831e-10),
    13: (-31.383, -1.9633e-02, 7.876e-03, -1.9577e-03, 3.1443e-04, -3.5101e-05, 2.6093e-06, -1.1614e-07, 2.4816e-09, -1.1847e-11),
    14: (-6.1048, 6.4309e-03, -2.522e-03, 2.3866e-04, -2.2966e-05, 2.4621e-06, -2.0849e-07, 1.0727e-08, -2.9182e-10, 3.505e-12),
    15: (-0.59734, 1.4097e-02, -5.3533e-03, 7.6007e-04, -7.4338e-05, 5.303e-06, -2.7253e-07, 9.5021e-09, -1.9748e-10, 1.8118e-12),
    16: (-0.71302, -4.7587e-03, 1.2967e-04, 3.6682e-05, -1.1523e-06, -1.2668e-07, 1.1025e-08, -3.7145e-10, 6.0802e-12, -4.0108e-14),
    17: (-72.948, -5.4882e-03, 1.1603e-04, 1.4318e-05, -2.743e-06, 2.6307e-07, -1.4103e-08, 4.1917e-10, -6.4471e-12, 4.0011e-14),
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
