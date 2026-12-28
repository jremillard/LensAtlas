"""US10641990B2/embodiment-1: miniature camera lens, 6 elements, 3.803 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.803 / 2.1
HALF_FIELD = 38.21

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (2.374, 0.24, (1.7174, 29.5)),
    (1.764, 0.048, None),
    (1.764, 0.617, (1.5445, 55.99)),
    (-8.915, 0.631, None),  # 5
    (-6.204, 0.495, (1.651, 21.51)),
    (11.126, 0.21, None),
    (-2.482, 0.471, (1.713, 53.94)),
    (-1.69, 0.035, None),
    (4.119, 0.617, (1.5352, 56.09)),  # 10
    (-6.584, 0.656, None),
    (-1.82, 0.24, (1.5352, 56.09)),
    (5.862, 0.181, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.864, -3.1456e-04, -3.2733e-02, -3.5064e-02, 4.0885e-02, 2.9175e-02, -8.5169e-02, 4.4946e-02),
    3: (-4.491, 1.0266e-02, -2.9238e-02, -7.2329e-02, 1.0232e-01, -4.0799e-02, -2.4502e-02, 2.2251e-02),
    4: (-3.0578, 5.5029e-02, 5.6063e-03, -3.2038e-02, 3.652e-02, -6.2861e-03, -4.1815e-03, -2.8266e-04),
    5: (0.0, -3.4241e-02, 4.0744e-03, 2.9171e-02, -3.5686e-02, 3.4827e-02, -1.9472e-02, 1.1754e-03),
    6: (0.0, -1.753e-01, 1.2686e-02, 4.1271e-02, -7.6812e-02, 1.1735e-02, 6.7236e-02, -4.5026e-02),
    7: (0.0, -1.3424e-01, 4.6913e-02, -1.2034e-02, 3.9571e-03, 2.5495e-03, -1.4893e-03, 3.1462e-04),
    8: (1.7865, 4.4973e-02, -1.5157e-02, 1.7987e-02, 1.5622e-03, -1.6615e-03, -1.8034e-04, 3.4612e-04),
    9: (-3.0655, -4.7587e-02, 9.2549e-03, 6.1893e-03, -1.1168e-03, -1.0528e-04, 2.7232e-04, -4.3302e-05),
    10: (0.0, -2.8752e-02, 1.785e-03, 4.6768e-04, -2.1386e-04, -3.3098e-05, 5.2638e-06, -7.9729e-07),
    11: (0.0, 3.8606e-03, 2.1119e-03, 4.3123e-04, -1.1727e-04, -4.2402e-05, -1.699e-06, 1.5773e-06),
    12: (-3.6303, -3.1006e-02, 5.4084e-03, 6.5373e-04, -7.2754e-05, -1.1012e-05, -1.1925e-06, 4.809e-07),
    13: (1.4584, -2.583e-02, 1.8743e-03, 2.3392e-05, -1.6253e-05, -2.8903e-06, 1.816e-08, 4.2975e-08),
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
