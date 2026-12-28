"""US11209622B2/embodiment-3: miniature camera lens, 6 elements, 3.924 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.924 / 2.1
HALF_FIELD = 39.395

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (2.137, 0.22, (1.6713, 19.24)),
    (2.559, 0.03, None),
    (3.38, 0.649, (1.5449, 55.93)),
    (-4.431, 0.125, None),  # 5
    (133.597, 0.22, (1.6713, 19.24)),
    (2.979, 0.401, None),
    (3.189, 0.506, (1.651, 21.51)),
    (3.732, 0.38, None),
    (-36.737, 0.622, (1.5449, 55.93)),  # 10
    (-1.295, 0.39, None),
    (-3.69, 0.392, (1.5449, 55.93)),
    (1.687, 0.741, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.3844, -2.4095e-02, -3.852e-02, -3.768e-03, -1.3636e-02, -5.6652e-03, 3.1338e-02, -1.3484e-02),
    3: (-2.7074, -2.8767e-02, -1.4437e-02, -1.3996e-02, -2.7735e-03, 9.7611e-03, 6.4897e-03, -5.7728e-03),
    4: (2.119, 4.023e-03, 2.5264e-02, -2.6044e-03, -4.7352e-05, -3.3684e-03, -1.758e-03, 1.1197e-03),
    5: (-3.3962, 5.5372e-03, -4.0032e-02, 1.5691e-02, 7.9312e-03, -1.6087e-03, -2.9712e-03, 7.9092e-04),
    6: (0.0, -4.4628e-02, -1.2486e-03, 1.2341e-02, 5.951e-03, 6.1514e-04, -8.8532e-04, 1.1602e-04),
    7: (-13.917, -3.7513e-03, 1.3647e-02, 8.4698e-03, -2.7925e-03, 2.2765e-04, 1.6871e-03, 7.7087e-04),
    8: (0.16369, -5.5362e-02, 1.458e-02, 1.6371e-04, -1.2024e-03, -3.0856e-04, 5.0238e-06, -2.1525e-05),
    9: (-0.018252, -5.1923e-02, 2.8348e-03, 1.2029e-03, -2.6422e-05, -2.3177e-04, -9.1907e-05, 1.1025e-06),
    10: (0.0, -3.2688e-02, -2.6317e-03, -6.5292e-04, -5.8092e-04, -1.8029e-04, -1.4624e-05, 2.8886e-05),
    11: (-3.8908, -2.9877e-02, 1.326e-02, 1.2755e-03, -1.3262e-04, -4.412e-05, -9.1364e-06, 4.9257e-07),
    12: (0.0, -1.5195e-02, 2.9851e-03, 2.7413e-04, 1.9017e-05, -1.1809e-06, -5.925e-07, -5.8214e-08),
    13: (-10.047, -2.8199e-02, 3.6309e-03, -3.9023e-04, -1.2271e-05, 1.5301e-06, 2.1021e-07, -7.5296e-09),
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
