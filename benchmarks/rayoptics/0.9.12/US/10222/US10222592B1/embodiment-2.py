"""US10222592B1/embodiment-2: miniature camera lens, 6 elements, 3.801 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.801 / 2.1
HALF_FIELD = 38.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (2.479, 0.24, (1.6397, 23.53)),
    (1.443, 0.047, None),
    (1.426, 0.596, (1.5445, 55.99)),
    (-12.909, 0.554, None),  # 5
    (8.993, 0.241, (1.6613, 20.37)),
    (4.473, 0.388, None),
    (-2.229, 0.725, (1.5445, 55.99)),
    (-1.386, 0.03, None),
    (3.098, 0.33, (1.8014, 45.45)),  # 10
    (5.031, 0.832, None),
    (-3.191, 0.25, (1.8208, 42.71)),
    (6.203, 0.143, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-19.033, -5.508e-03, -4.3422e-02, -4.4228e-02, 6.7714e-02, 3.403e-02, -1.1575e-01, 5.9676e-02),
    3: (-9.2042, -2.507e-02, -2.2661e-02, -5.9937e-02, 9.6088e-02, -4.5432e-02, -1.8265e-02, 2.0068e-02),
    4: (-7.2542, 6.7222e-02, 2.2099e-02, -4.0789e-02, 3.4745e-02, -3.6543e-03, -6.9311e-03, 1.8832e-03),
    5: (0.0, -3.157e-02, 1.9539e-02, 3.0469e-02, -4.147e-02, 2.7439e-02, -1.6183e-02, 3.5895e-03),
    6: (0.0, -2.4695e-01, -9.344e-04, 4.6269e-02, -7.9152e-02, 9.8709e-03, 7.2411e-02, -3.7906e-02),
    7: (0.0, -1.9955e-01, 4.2799e-02, -1.3556e-02, 2.2263e-03, 4.526e-03, 1.9628e-04, 6.4311e-04),
    8: (1.6798, 5.2478e-02, -3.9907e-02, 9.9335e-03, -5.1021e-04, -1.5248e-03, 2.7544e-04, 1.1431e-03),
    9: (-1.9587, -6.2571e-02, 2.043e-03, 2.6039e-03, -1.5609e-03, -1.9264e-04, 3.9203e-04, -4.1078e-05),
    10: (0.0, -3.8429e-02, 3.2341e-03, 4.8274e-05, -3.1667e-04, -1.5319e-05, 2.3464e-05, -4.5332e-06),
    11: (0.0, -1.3214e-02, -4.0963e-04, 4.312e-04, -2.19e-05, -2.5053e-05, -1.1314e-06, 7.5452e-07),
    12: (-9.1592, -3.004e-02, 5.1741e-03, 5.5572e-04, -9.1612e-05, -1.3363e-05, -1.0637e-06, 5.2396e-07),
    13: (3.3201, -3.87e-02, 3.9688e-03, -6.473e-07, -3.2073e-05, -5.8621e-06, 1.3244e-08, 9.7115e-08),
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
