"""US11314057B2/embodiment-2: miniature camera lens, 6 elements, 3.338 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 3.338 / 1.9
HALF_FIELD = 38.715

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.251, None),  # 1: stop
    (1.626, 0.584, (1.5457, 55.95)),
    (2.531, 0.052, None),
    (2.591, 0.181, (1.6664, 20.4)),
    (2.494, 0.171, None),  # 5
    (12.811, 0.334, (1.5457, 55.95)),
    (12.693, 0.101, None),
    (21.157, 0.247, (1.6664, 20.4)),
    (6.977, 0.107, None),
    (-11.115, 0.643, (1.5457, 55.95)),  # 10
    (-1.128, 0.898, None),
    (-9.077, 0.198, (1.5137, 56.26)),
    (1.709, 0.348, None),
    (0.0, 0.21, (1.5183, 64.17)),
    (0.0, 0.416, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.14671, 1.3346e-03, 4.7315e-02, -1.375e-01, 3.3177e-01, -3.8213e-01, 2.2389e-01, -4.9425e-02),
    3: (-17.281, -1.7251e-01, 4.3377e-01, -4.5609e-01, 4.462e-01, -2.9046e-01, -2.2141e-01, -1.0484e-01),
    4: (-7.0262, -3.3753e-01, 6.825e-01, -4.3104e-01, -1.9818e-02, 7.5382e-02, -1.9883e-01, -2.6116e-01),
    5: (-3.2477, -1.525e-01, 5.8429e-01, -8.7615e-01, 1.5195e+00, -2.1994e+00, 1.7653e+00, -5.7909e-01),
    6: (184.74, -1.431e-01, -7.0152e-02, 2.4084e-01, -1.0982e+00, 1.5444e+00, -1.0569e+00, -1.4184e-01),
    7: (62.483, -2.4447e-01, -2.6299e-01, 1.2619e+00, -2.8068e+00, 2.5877e+00, -1.0998e+00, 1.3262e-01),
    8: (-789.99, -4.4465e-01, 1.303e-01, 1.3238e-01, 4.6806e-01, -2.1157e+00, 2.0785e+00, -5.8304e-01),
    9: (29.109, -2.7948e-01, 2.3218e-02, 3.2045e-01, -4.1727e-01, 1.8191e-01, -2.6111e-02, 9.0659e-04),
    10: (79.257, -1.7349e-02, -8.3243e-02, -5.27e-02, 3.2387e-01, -3.8506e-01, 1.612e-01, -1.6299e-02),
    11: (-1.5803, -4.0208e-02, -1.4807e-02, -9.9822e-02, 1.484e-01, -9.4929e-02, 1.859e-02, 1.7086e-04),
    12: (31.71, -2.837e-01, 1.0892e-01, 2.5165e-03, -1.6007e-02, 4.2677e-03, -5.6616e-04, -4.1261e-05),
    13: (-8.0711, -1.8322e-01, 1.0698e-01, -4.51e-02, 1.3613e-02, -2.6813e-03, 2.7359e-04, -9.4489e-06),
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
