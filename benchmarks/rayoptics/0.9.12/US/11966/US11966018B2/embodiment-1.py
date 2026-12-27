"""US11966018B2/embodiment-1: miniature camera lens, 9 elements, 4.683 mm, f/1.95. RayOptics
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
EPD = 4.683 / 1.95
HALF_FIELD = 42.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.033, None),  # 1: stop
    (19.689, 0.384, (1.5444, 55.82)),
    (-7.096, 0.03, None),
    (7.098, 0.312, (1.67, 19.39)),
    (8.547, 0.241, None),  # 5
    (-17.724, 0.457, (1.5346, 55.69)),
    (-6.443, 0.051, None),
    (-6.75, 0.29, (1.661, 20.53)),
    (19.498, 0.307, None),
    (14.735, 0.6, (1.5444, 55.82)),  # 10
    (-9.106, 0.03, None),
    (13.773, 0.33, (1.661, 20.53)),
    (13.224, 0.879, None),
    (-2.91, 0.851, (1.5346, 55.69)),
    (-1.358, 0.033, None),  # 15
    (2.24, 0.438, (1.5661, 37.71)),
    (1.91, 0.202, None),
    (9.499, 0.65, (1.5444, 55.82)),
    (2.024, 1.1, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.38, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (82.778, 1.3341e-02, 4.2571e-03, -3.5587e-02, 8.3245e-02, -1.2234e-01, 1.1041e-01, -5.9983e-02, 1.7986e-02, -2.2874e-03),
    3: (-70.759, 4.0022e-02, -9.5843e-02, 2.0489e-01, -3.3498e-01, 3.6614e-01, -2.6001e-01, 1.1441e-01, -2.817e-02, 2.9434e-03),
    4: (26.78, -7.9247e-03, -4.9667e-02, 9.2182e-02, -7.5115e-02, -2.3565e-02, 1.1859e-01, -1.1223e-01, 4.7463e-02, -7.8564e-03),
    5: (-10.865, -4.1845e-02, 4.7144e-02, -7.7415e-02, 1.8145e-01, -2.8311e-01, 2.8589e-01, -1.7331e-01, 5.7424e-02, -7.9466e-03),
    6: (-56.939, -1.5709e-02, 2.4982e-03, -3.5072e-02, 6.1929e-02, -5.6383e-02, 2.8378e-02, -5.8057e-03, 0.0, 0.0),
    7: (3.8365, -1.5842e-02, -1.8286e-02, -1.1052e-01, 2.7442e-01, -2.61e-01, 1.1516e-01, -1.9732e-02, 0.0, 0.0),
    8: (18.59, -2.4311e-02, 1.0273e-02, -1.2072e-01, 2.7972e-01, -2.6756e-01, 1.176e-01, -1.8236e-02, -1.8286e-03, 5.3606e-04),
    9: (-78.627, -3.4141e-02, 3.4766e-03, -1.4438e-02, 2.5857e-02, -2.2392e-02, 8.4965e-03, -1.1853e-03, 0.0, 0.0),
    10: (-99.0, -1.2269e-03, 1.0172e-02, -4.0883e-02, 3.808e-02, -2.0446e-02, 6.027e-03, -7.1224e-04, 0.0, 0.0),
    11: (23.255, -3.479e-02, 8.2335e-02, -1.2153e-01, 9.0652e-02, -3.8531e-02, 8.5511e-03, -7.4799e-04, 0.0, 0.0),
    12: (-99.0, -4.7545e-02, -2.9009e-02, 5.7824e-02, -8.7377e-02, 7.8631e-02, -4.0311e-02, 1.1578e-02, -1.7225e-03, 1.0309e-04),
    13: (-33.105, -1.0306e-02, -6.9055e-02, 8.8524e-02, -7.6652e-02, 4.4892e-02, -1.6873e-02, 3.8756e-03, -4.9515e-04, 2.7148e-05),
    14: (-13.455, -1.8594e-02, 5.4405e-03, -3.9443e-03, 9.3146e-04, -6.9889e-05, 0.0, 0.0, 0.0, 0.0),
    15: (-2.9524, -3.4517e-02, 8.9075e-03, -2.1942e-03, 3.205e-04, -7.3088e-06, 0.0, 0.0, 0.0, 0.0),
    16: (-4.8311, -1.9434e-02, -2.9341e-02, 2.2652e-02, -8.3509e-03, 1.8907e-03, -2.7586e-04, 2.5062e-05, -1.2764e-06, 2.7635e-08),
    17: (-1.8618, -4.3455e-02, 1.4802e-02, -7.1658e-03, 2.2139e-03, -4.1707e-04, 4.8329e-05, -3.3543e-06, 1.278e-07, -2.0568e-09),
    18: (-46.833, 8.1151e-02, -3.2141e-02, 4.3801e-03, -1.1947e-04, -3.3561e-05, 4.4432e-06, -2.5048e-07, 7.0421e-09, -8.0776e-11),
    19: (-0.81663, -3.7816e-02, 4.5613e-03, -1.1237e-03, 2.3464e-04, -2.9691e-05, 2.2374e-06, -9.939e-08, 2.4116e-09, -2.4762e-11),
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
