"""US10585264B2/embodiment-1: miniature camera lens, 6 elements, 3.875 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.875 / 1.8
HALF_FIELD = 42.185

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (3.021, 0.672, (1.7093, 60.54)),
    (7.228, 0.044, None),
    (5.492, 0.618, (1.5328, 48.6)),
    (-12.032, 0.064, None),  # 5
    (-4.804, 0.202, (1.606, 25.3)),
    (-2.406, 0.091, None),
    (-1.57, 0.245, (1.615, 25.3)),
    (-8.309, 0.104, None),
    (5.153, 0.975, (1.544, 56.2)),  # 10
    (-1.912, 0.831, None),
    (-2.691, 0.505, (1.7093, 47.27)),
    (3.465, 0.362, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.23, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.17257, -3.0735644e-02, -5.619301e-03, -6.19316e-04, -2.1584533e-02, 2.8235206e-02, -1.7705134e-02, 2.393684e-03),
    3: (29.912, -1.8690494e-01, 6.4554534e-02, -3.1583067e-02, 8.182361e-03, -3.11694e-03, -2.396027e-03, 6.26802e-04),
    4: (17.145, -1.9553621e-01, 4.1397156e-02, 1.920738e-02, -2.0556322e-02, 1.0813342e-02, -1.1141167e-02, 9.36446e-04),
    5: (-240.45, -1.0037229e-01, -1.6883101e-01, 1.6995155e-01, -5.0531151e-02, 3.148577e-03, -1.22285e-03, 1.49759e-04),
    6: (9.3005, -6.5348159e-02, -1.7338495e-01, 1.3656368e-01, 3.645857e-03, -9.445491e-03, -3.245156e-03, 1.040575e-03),
    7: (-1.356, -3.1562267e-02, -8.3681277e-02, 8.5526821e-02, -1.7703001e-02, 2.475847e-03, -2.232878e-03, 2.95524e-04),
    8: (-0.17553, -1.5067661e-02, 5.7419735e-02, 2.7151318e-02, -1.3902684e-02, -5.427797e-03, 2.386893e-03, 1.71e-05),
    9: (-70.861, -7.4331372e-02, 8.0623933e-02, -1.6959157e-02, -5.15856e-04, 1.093916e-03, -1.39093e-04, 2.96e-06),
    10: (8.7989, -5.7667228e-02, 2.0940008e-02, -2.2671119e-02, 6.470794e-03, -1.055532e-03, 1.65e-05, 1.11783e-04),
    11: (-0.032037, 9.8077175e-02, -3.0873507e-02, 2.409263e-03, -1.26e-05, -2.0814e-04, 1.05174e-04, 2.94e-05),
    12: (-0.0034893, 2.9500726e-02, -5.5262142e-02, 2.4238434e-02, -7.306756e-03, 9.38939e-04, 1.56846e-04, -3.62e-05),
    13: (-0.73125, -4.805778e-02, 6.555123e-03, -4.31115e-04, -4.38e-05, 1.14e-05, -7.94e-07, 1.54e-08),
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
