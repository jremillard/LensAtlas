"""US10222593B1/embodiment-2: miniature camera lens, 6 elements, 3.801 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.801 / 2.2
HALF_FIELD = 38.02

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (2.581, 0.23, (1.5352, 56.09)),
    (1.553, 0.057, None),
    (1.066, 0.3, (1.5935, 67)),
    (1.858, 0.257, None),  # 5
    (2.81, 0.23, (1.8467, 23.78)),
    (1.943, 0.24, None),
    (6.61, 0.787, (1.5352, 56.09)),
    (-1.971, 0.687, None),
    (-2.164, 0.4, (1.6613, 20.37)),  # 10
    (-4.074, 0.176, None),
    (1.236, 0.594, (1.5352, 56.09)),
    (1.005, 0.525, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.086218, -2.6786e-02, 7.7602e-02, -9.5343e-04, 2.3808e-02, -1.2384e-01, 2.9173e-01, -1.4491e-01),
    3: (-8.9979, -2.4977e-01, 2.7446e-01, 2.4316e-01, -5.1247e-01, 5.173e-02, 6.1404e-01, -2.5706e-01),
    4: (-0.0063516, -4.5347e-01, 2.1657e-01, -1.7735e-01, -1.3617e-01, 1.0974e-01, 1.9514e-01, -2.2129e-01),
    5: (0.7446, 2.3881e-02, -2.957e-01, 1.3071e-01, 2.9945e-02, -2.7168e-02, -7.9005e-02, 1.2867e-02),
    6: (0.097742, -2.3596e-01, 1.3356e-01, -7.6286e-03, -1.9168e-03, -4.3287e-03, -2.8996e-03, -4.6275e-03),
    7: (-0.068108, -2.6504e-01, 1.8756e-01, -5.41e-02, -1.8738e-03, -3.4851e-03, 6.0493e-03, 3.0089e-03),
    8: (-24.722, -1.9683e-02, -4.7724e-03, 3.3256e-02, -1.4896e-02, -6.4187e-03, 2.2976e-03, 6.6947e-04),
    9: (-0.82304, -8.8648e-03, -1.1811e-02, 1.223e-02, 1.9223e-03, -5.8077e-04, -1.2701e-04, -3.0202e-04),
    10: (-25.824, -3.0179e-02, 6.8116e-03, 5.4558e-04, 7.9107e-04, 1.3182e-04, -1.4366e-04, 1.462e-05),
    11: (0.83161, 3.1798e-02, -1.2355e-02, 4.0511e-03, -2.108e-04, 4.4854e-05, 4.825e-05, -1.5139e-05),
    12: (-6.1114, -1.0098e-01, 1.7367e-02, -2.8052e-03, 1.6987e-04, 7.5111e-05, 1.3269e-05, -3.8887e-06),
    13: (-3.6004, -5.9686e-02, 1.3259e-02, -2.0274e-03, 9.9744e-05, 1.5048e-05, -2.3484e-06, 8.0735e-08),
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
