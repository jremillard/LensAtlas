"""US11314052B2/embodiment-3: miniature camera lens, 6 elements, 3.919 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.919 / 2.1
HALF_FIELD = 39.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.03, None),  # 1: stop
    (7.941, 0.235, (1.5449, 55.93)),
    (-8.208, 0.03, None),
    (2.632, 0.631, (1.5449, 55.93)),
    (-24.393, 0.04, None),  # 5
    (72.11, 0.22, (1.651, 21.51)),
    (2.911, 0.338, None),
    (4.009, 0.253, (1.651, 21.51)),
    (6.09, 0.513, None),
    (-4.169, 0.438, (1.5449, 55.93)),  # 10
    (-1.264, 0.516, None),
    (-2.046, 0.4, (1.5449, 55.93)),
    (2.929, 0.677, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.3842e-01, 1.8071e-01, -3.2629e-02, -3.2656e-03, -3.7657e-03, -4.3633e-02, 3.5317e-02),
    3: (0.0, 1.9069e-02, 1.2613e-01, 3.8551e-02, -8.7913e-02, -8.3792e-03, 2.3771e-02, 1.372e-02),
    4: (1.895, 1.3389e-01, -4.2539e-02, 1.231e-02, -3.8091e-02, -2.3719e-02, 4.4438e-02, -3.0075e-02),
    5: (0.0, -1.1704e-01, 1.4322e-01, -1.8807e-01, 1.4543e-02, 5.6687e-02, 1.0541e-02, -2.5243e-02),
    6: (0.0, -5.2528e-02, 1.9058e-01, -2.1359e-01, -2.199e-02, 6.8345e-02, 1.2979e-01, -8.2812e-02),
    7: (-1.6815, 3.0806e-02, 5.3228e-02, 5.3929e-02, -5.6305e-02, -1.7256e-01, 2.7355e-01, -4.3902e-02),
    8: (1.479, -1.2299e-01, 3.1923e-02, 1.3574e-02, -3.2384e-02, 1.1446e-02, 2.7637e-02, -2.4266e-02),
    9: (3.12, -9.8439e-02, 1.7922e-02, -2.6705e-02, 2.899e-02, 2.8236e-03, -6.1558e-04, -3.0578e-03),
    10: (6.8715, 1.1297e-02, -2.9792e-02, 3.8321e-02, -4.429e-02, 1.8472e-02, -6.3672e-04, -4.0938e-04),
    11: (-3.9135, -3.884e-02, 2.8689e-02, 1.3732e-02, -1.2298e-02, 1.7576e-03, 3.1102e-04, -7.3602e-05),
    12: (-13.649, -9.5591e-02, 4.1313e-02, -7.5597e-03, 6.7013e-04, -1.0251e-05, -3.6599e-06, 2.8915e-07),
    13: (-12.745, -6.7113e-02, 2.408e-02, -6.4858e-03, 8.438e-04, -1.9648e-05, -7.927e-06, 7.0249e-07),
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
