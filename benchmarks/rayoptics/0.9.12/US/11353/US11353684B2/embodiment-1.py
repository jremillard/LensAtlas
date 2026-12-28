"""US11353684B2/embodiment-1: miniature camera lens, 6 elements, 3.791 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.791 / 2.1
HALF_FIELD = 38.175

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.03, None),  # 1: stop
    (2.4209, 0.23, (1.6713, 19.24)),
    (1.7681, 0.03, None),
    (1.6542, 0.62, (1.5445, 55.99)),
    (-12.7351, 0.459, None),  # 5
    (31.9978, 0.253, (1.6713, 19.24)),
    (7.0603, 0.36, None),
    (-2.4306, 0.783, (1.5449, 55.93)),
    (-1.4457, 0.03, None),
    (4.8108, 0.61, (1.5352, 56.09)),  # 10
    (-8.8116, 0.482, None),
    (-2.079, 0.23, (1.713, 53.87)),
    (3.8465, 0.159, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.0255, -6.2596e-02, 8.189e-03, -3.8409e-02, -8.9454e-02, 2.5436e-01, -2.4852e-01, 9.0884e-02),
    3: (-10.956, 1.6244e-03, 2.9087e-02, -2.7003e-01, 3.9058e-01, -3.3583e-01, 1.5429e-01, -2.2866e-02),
    4: (-9.8005, 1.2131e-01, 3.6869e-02, -1.3279e-01, 1.563e-01, -6.8661e-02, -3.1395e-03, 8.7605e-03),
    5: (3.8151, -3.7396e-02, 1.5911e-02, 1.0218e-01, -1.8623e-01, 3.004e-01, -2.6865e-01, 8.4285e-02),
    6: (-86.384, -2.2323e-01, -1.1426e-02, 7.3059e-02, -1.7271e-02, -1.6325e-03, 2.6393e-02, -3.511e-02),
    7: (-32.915, -1.429e-01, 3.9595e-03, 2.1907e-02, 9.2609e-03, 4.7987e-03, -3.7479e-03, -8.9083e-04),
    8: (2.938, 7.6661e-02, -6.2958e-02, 5.5223e-03, 1.4833e-03, -3.0817e-03, 8.1608e-04, 5.6767e-03),
    9: (-2.6056, -7.0316e-02, 1.5849e-02, -6.3686e-03, -1.5734e-03, -5.6951e-04, 2.5996e-05, 3.1745e-04),
    10: (0.44619, -6.7119e-02, 1.3174e-02, -4.1255e-03, -6.4853e-04, 2.6137e-04, 8.7769e-05, -2.7494e-05),
    11: (20.188, -1.4806e-02, -1.2624e-02, 7.8268e-04, 3.1974e-04, 3.3854e-05, 6.9262e-06, 2.0659e-06),
    12: (-7.6641, -7.55e-02, 5.2465e-03, 1.2425e-03, -3.9299e-05, -1.4981e-05, -1.6286e-06, 1.3137e-06),
    13: (-13.332, -5.0876e-02, 1.2686e-02, -1.7111e-03, 2.6354e-05, 8.5337e-06, 5.2196e-07, -1.2338e-07),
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
