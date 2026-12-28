"""US11314044B2/embodiment-1: miniature camera lens, 6 elements, 3.238 mm, f/2.04. RayOptics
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
EPD = 3.238 / 2.04
HALF_FIELD = 44.97

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.01, None),  # 1: stop
    (4.346, 0.294, (1.5445, 55.99)),
    (18.578, 0.043, None),
    (2.525, 0.497, (1.5445, 55.99)),
    (-83.019, 0.164, None),  # 5
    (23.832, 0.212, (1.6613, 20.37)),
    (4.762, 0.323, None),
    (-3.272, 0.398, (1.5352, 56.09)),
    (-1.93, 0.127, None),
    (-0.796, 0.297, (1.6713, 19.24)),  # 10
    (-1.157, 0.03, None),
    (1.046, 0.891, (1.5352, 56.09)),
    (1.069, 1.015, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-8.962, -1.4115e-01, -8.2262e-02, 7.1533e-02, 1.9623e-01, -8.8715e-01, 1.3831e+00, -7.4679e-01),
    3: (-107.54, -2.994e-01, 2.5733e-01, -1.784e-01, -3.2474e-02, 3.4518e-01, -4.8556e-01, 2.5679e-01),
    4: (-11.419, -3.364e-03, 1.7505e-01, -8.898e-02, -8.4614e-02, -8.1561e-03, 4.009e-02, 3.0879e-02),
    5: (100.02, -2.8106e-02, -1.1684e-01, -1.0823e-01, 1.7635e-01, -5.9108e-02, -2.5327e-02, 7.6451e-02),
    6: (145.13, -1.4897e-01, -1.3553e-01, -8.0848e-02, 1.9595e-01, 2.0019e-01, -1.2122e-02, -1.2394e-01),
    7: (3.8888, -5.0585e-02, -7.5775e-02, 2.1082e-02, 8.5102e-02, 2.6198e-02, -5.2499e-02, 3.2065e-02),
    8: (-2.3582, -1.1929e-01, 3.0579e-02, 1.1021e-02, -4.5194e-02, -2.5273e-02, 8.1112e-02, -5.8099e-03),
    9: (1.5419, -1.0923e-01, 5.6708e-02, 2.6247e-02, 1.0244e-02, 1.3142e-02, 5.7469e-03, -3.253e-03),
    10: (-5.9933, -7.7307e-03, 4.7241e-03, 8.9972e-03, -1.6613e-03, -5.2367e-03, -1.9339e-03, 8.557e-04),
    11: (-3.8905, 4.3434e-02, -1.7087e-02, -1.5949e-03, 2.344e-04, 1.3197e-04, 2.7097e-05, -4.9931e-05),
    12: (-7.1137, -7.2305e-02, 1.1056e-02, 1.1812e-04, -4.6284e-05, -5.5484e-06, -2.0699e-06, 3.2824e-07),
    13: (-4.4029, -3.8282e-02, 6.8781e-03, -9.4851e-04, 5.2258e-05, -5.2537e-07, -7.344e-08, 8.8011e-09),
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
