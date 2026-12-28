"""US10613294B2/embodiment-2: miniature camera lens, 6 elements, 3.736 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.736 / 2
HALF_FIELD = 43.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.246, None),  # 1: stop
    (1.782, 0.434, (1.7016, 56.3)),
    (3.245, 0.295, None),
    (12.303, 0.358, (1.514, 56.8)),
    (-21.886, 0.117, None),  # 5
    (-1662.61, 0.398, (1.7654, 20.5)),
    (-45.123, 0.215, None),
    (-3.129, 0.669, (2.2, 48.35)),
    (-1.78, 0.101, None),
    (-1.564, 0.25, (2.0964, 25.6)),  # 10
    (-4.816, 0.303, None),
    (1.641, 1.011, (1.6507, 25.72)),
    (1.780361, 0.504, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.493, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.60618, -3.981791e-03, 6.264354e-03, -1.2351797e-02, 1.3557025e-02, -1.1608185e-02, 1.491913e-03, -4.14627e-04),
    3: (1.5277, 7.009519e-03, -3.715036e-03, -4.335198e-03, -2.744787e-03, -7.525764e-03, 5.061572e-03, -1.1959058e-02),
    4: (-532.34, -9.413682e-03, -5.3652352e-02, -6.279656e-03, 3.0424329e-02, -7.1440996e-02, 2.7439506e-02, -5.115334e-03),
    5: (162.08, -8.2153491e-02, -4.286048e-02, -3.3763359e-02, 5.9320811e-02, -5.6302886e-02, 2.7664834e-02, -3.24144e-03),
    6: (-12853000000000000000000.0, -6.744105e-02, -4.7675153e-02, -3.7173969e-02, 5.98647e-04, 1.8973149e-02, -4.596947e-03, -4.400528e-03),
    7: (-45215.0, -3.8771937e-02, 6.6442381e-02, -1.3999673e-01, 1.4244149e-01, -9.0055626e-02, 2.0387625e-02, 3.410448e-03),
    8: (4.3578, -2.1910793e-02, 2.9016613e-02, 6.2532243e-02, -5.8125541e-02, -1.0060427e-02, 2.3291018e-02, -4.553235e-03),
    9: (-0.27172, 1.1123939e-02, -3.4358246e-02, 5.4176828e-02, -3.9604005e-02, 1.5024455e-02, -2.993571e-03, 3.26891e-04),
    10: (-2.4822, 2.7156064e-02, -1.9231226e-01, 3.6647073e-01, -4.357759e-01, 3.0360844e-01, -1.1070406e-01, 1.601262e-02),
    11: (0.25652, -1.6375213e-01, 2.4327403e-01, -2.5581727e-01, 1.7071328e-01, -6.3998953e-02, 1.23e-02, -9.53e-04),
    12: (-9.7767, -1.6375213e-01, 3.1508393e-02, -1.94429e-03, -2.63542e-04, 8.93e-06, 6.61e-06, -5.48e-07),
    13: (-4.5709, -1.2312746e-01, 1.7655595e-02, -2.993932e-03, 2.97932e-04, -1.67e-05, 4.8e-07, -6.53e-09),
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
