"""US10353170B2/embodiment-3: miniature camera lens, 6 elements, 4.342 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.342 / 2.2
HALF_FIELD = 41.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (2.046, 0.476, (1.741, 52.64)),
    (6.969, 0.053, None),
    (7.45, 0.285, (1.6448, 22.44)),
    (3.226, 0.377, None),  # 5
    (-14.935, 0.614, (1.741, 52.64)),
    (-4.419, 0.382, None),
    (-3.895, 0.328, (1.6355, 23.97)),
    (-10.336, 0.421, None),
    (3.197, 0.567, (1.5352, 56.12)),  # 10
    (-30.097, 0.751, None),
    (-1.508, 0.25, (1.5352, 56.12)),
    (-8.682, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.14, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.74996, -2.9355e-03, -6.0586e-03, -2.4853e-02, -4.0026e-03, -6.0216e-03, 1.2116e-02, -8.4013e-03),
    3: (2.2335, -1.3444e-01, 8.4159e-02, -3.2081e-02, -2.7587e-02, 1.1904e-02, 4.0215e-03, -4.4498e-03),
    4: (32.579, -1.4926e-01, 1.9572e-01, -5.6193e-02, -2.6119e-02, 1.2025e-02, 1.4589e-02, -1.1598e-02),
    5: (5.9174, -2.2709e-02, 6.9227e-02, -2.7818e-02, 1.7501e-02, -3.5935e-02, 4.1439e-02, -1.6223e-02),
    6: (0.0, -5.2545e-02, -1.6755e-02, -8.6368e-03, -9.1819e-03, 3.5768e-02, -2.065e-02, 1.545e-02),
    7: (-22.205, -6.441e-02, -1.5864e-02, 9.9503e-03, 6.9496e-03, -1.2779e-02, 9.2522e-03, -1.2574e-03),
    8: (-39.484, -1.2495e-01, 7.4745e-02, -1.3192e-02, -4.5398e-04, 2.2691e-03, -1.2948e-03, 1.3933e-04),
    9: (-116.42, -1.145e-01, 5.9502e-02, -1.5754e-03, -2.1889e-03, -3.241e-04, 1.1525e-04, -1.226e-07),
    10: (-3.0421, -6.7964e-02, 1.5065e-03, 1.5665e-03, -1.5163e-03, 6.708e-04, -1.6538e-04, 1.005e-05),
    11: (0.0, 1.5763e-02, -2.715e-02, 8.9299e-03, -1.5734e-03, 1.635e-04, -1.6872e-05, 1.177e-06),
    12: (-1.7661, 2.1966e-02, -1.574e-02, 5.8145e-03, -9.9037e-04, 8.9666e-05, -4.2272e-06, 8.4067e-08),
    13: (-8.3853, 4.6013e-03, -8.2789e-03, 2.6551e-03, -5.1152e-04, 5.2737e-05, -2.6532e-06, 5.9957e-08),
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
