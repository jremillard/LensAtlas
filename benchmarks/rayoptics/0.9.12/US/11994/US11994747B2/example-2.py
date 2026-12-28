"""US11994747B2/example-2: miniature camera lens, 9 elements, 5.92 mm, f/2. RayOptics 0.9.12.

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
EPD = 5.92 / 2
HALF_FIELD = 38.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.418, 0.748, (1.5443, 55.9)),  # 1: stop
    (19.418, 0.079, None),
    (4.161, 0.24, (1.6707, 19.2)),
    (2.914, 0.304, None),
    (-36.658, 0.25, (1.6707, 19.2)),  # 5
    (18365.648, 0.308, None),
    (19.936, 0.455, (1.5443, 55.9)),
    (100.749, 0.075, None),
    (-55.127, 0.376, (1.5443, 55.9)),
    (-27.499, 0.294, None),  # 10
    (20.083, 0.443, (1.5443, 55.9)),
    (-8.666, 0.341, None),
    (-2.862, 0.288, (1.6707, 19.2)),
    (-3.116, 0.03, None),
    (5.824, 0.35, (1.5443, 55.9)),  # 15
    (5.087, 0.595, None),
    (33.032, 0.845, (1.5443, 55.9)),
    (2.813, 0.25, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.536, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.1612, -1.198e-03, -2.415e-03, 9.84e-04, -9.269e-04, -9.624e-05, 1.947e-04, -5.885e-05),
    2: (0.0, -3.015e-02, 3.737e-02, -3.048e-02, 1.608e-02, -5.319e-03, 8.72e-04, -5.793e-05),
    3: (-21.91, -3.232e-02, 3.055e-02, -8.972e-03, 4.674e-03, -1.665e-03, 4.756e-05, 5.205e-05),
    4: (-9.15, -7.265e-04, -6.763e-04, 2.037e-02, -4.123e-03, 4.185e-04, -1.162e-03, 4.462e-04),
    5: (0.0, 4.625e-02, -6.547e-03, 9.769e-03, 3.955e-03, -3.889e-03, -4.194e-04, 4.599e-04),
    6: (0.0, 5.106e-02, -7.237e-04, 4.238e-03, 2.113e-03, 1.397e-03, -3.443e-03, 1.016e-03),
    7: (0.0, -2.483e-02, -5.508e-03, 4.523e-03, -1.145e-03, 2.113e-04, 4.11e-04, -1.181e-04),
    8: (0.0, -3.724e-02, -1.177e-02, -4.633e-03, 3.558e-03, 2.682e-05, -3.303e-05, -5.181e-05),
    9: (0.0, -2.841e-02, -1.05e-02, 1.62e-03, 3.199e-05, 3.953e-04, 1.779e-04, -9.933e-05),
    10: (0.0, -4.947e-02, -3.506e-03, 3.256e-03, 1.686e-04, -2.276e-04, -3.713e-05, 2.119e-05),
    11: (0.0, -3.706e-02, -5.465e-03, -4.718e-03, 2.477e-04, 6.192e-04, 3.207e-05, -5.453e-05),
    12: (0.0, -2.872e-02, 7.806e-03, -4.366e-03, -6.353e-04, 1.118e-03, -2.947e-04, 2.341e-05),
    13: (0.6879, -6.141e-02, 2.736e-02, -9.952e-03, 4.134e-03, -7.289e-04, 2.832e-05, 2.96e-06),
    14: (-1.968, -4.658e-02, 1.115e-02, -5.939e-03, 2.518e-03, -3.785e-04, 1.614e-05, 1.515e-07),
    15: (0.0, -2.156e-02, -4.637e-03, 8.477e-04, 1.075e-04, -7.186e-05, 8.672e-06, -2.502e-07),
    16: (0.0, -3.449e-02, 4.171e-03, -7.246e-04, 5.92e-05, -4.158e-06, 2.659e-07, 1.454e-09),
    17: (0.0, -8.483e-02, 1.706e-02, -1.786e-03, 1.417e-04, -8.673e-06, 3.105e-07, -4.152e-09),
    18: (-8.357, -4.187e-02, 1.125e-02, -2.064e-03, 2.358e-04, -1.585e-05, 5.738e-07, -8.599e-09),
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
