"""US11156807B2/embodiment-1: miniature camera lens, 6 elements, 3.488 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.488 / 1.8
HALF_FIELD = 41.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.276, None),  # 1: stop
    (1.944, 0.423, (1.5445, 55.99)),
    (3.574, 0.06, None),
    (2.075, 0.371, (1.6614, 20.41)),
    (1.921, 0.327, None),  # 5
    (10.838, 0.563, (1.5445, 55.99)),
    (20.469, 0.11, None),
    (3.294, 0.285, (1.6355, 23.97)),
    (2.11, 0.127, None),
    (8.802, 0.939, (1.5445, 55.99)),  # 10
    (-1.193, 0.496, None),
    (-8.46, 0.462, (1.5352, 56.12)),
    (1.444, 0.555, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.073, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.0923, -6.2098e-03, -9.4218e-03, 4.9921e-02, -6.4138e-02, 3.717e-02, 0.0, 0.0),
    3: (-60.255, -1.2909e-01, 3.0598e-01, -3.5028e-01, 2.4565e-01, -7.241e-02, 0.0, 0.0),
    4: (1.1236, -3.2925e-01, 3.9438e-01, -3.6537e-01, 1.1058e-01, 8.917e-02, -7.892e-02, 0.0),
    5: (0.0072834, -9.1434e-02, 1.3055e-02, 1.155e-01, -2.1666e-01, 1.6837e-01, -5.7493e-02, 0.0),
    6: (82.963, -2.7929e-02, -4.5716e-02, 1.6788e-03, 1.1311e-02, -3.6604e-02, 0.0, 0.0),
    7: (-89.993, -2.2034e-01, 2.7492e-01, -3.4691e-01, 6.7841e-02, 1.8345e-01, -1.651e-01, 4.5772e-02),
    8: (4.3939, -5.1487e-01, 5.6503e-01, -5.771e-01, 2.4645e-01, 1.3777e-02, -2.2592e-02, 0.0),
    9: (-12.346, -2.9677e-01, 3.7993e-01, -3.7308e-01, 2.3806e-01, -1.0202e-01, 2.8453e-02, -3.692e-03),
    10: (-89.998, -1.1934e-01, 1.112e-01, -4.2471e-02, -9.3641e-03, 1.0396e-02, -1.8507e-03, 0.0),
    11: (-5.1001, -1.9806e-01, 2.247e-01, -2.0792e-01, 1.3214e-01, -4.5969e-02, 8.0454e-03, -5.6219e-04),
    12: (-90.0, -9.7791e-02, 2.5093e-02, -1.1595e-03, -1.7275e-04, -7.2184e-06, 5.2195e-06, -3.3385e-07),
    13: (-5.3678, -6.6034e-02, 2.6944e-02, -8.2081e-03, 1.6557e-03, -2.1373e-04, 1.5562e-05, -4.7483e-07),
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
