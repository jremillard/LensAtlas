"""US10409038B2/embodiment-1: miniature camera lens, 6 elements, 3.802 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.802 / 2.1
HALF_FIELD = 38.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (2.156, 0.24, (1.6355, 23.97)),
    (1.592, 0.048, None),
    (1.633, 0.608, (1.5445, 55.99)),
    (-14.884, 0.623, None),  # 5
    (-11.171, 0.438, (1.6613, 20.37)),
    (9.972, 0.235, None),
    (-2.435, 0.386, (1.713, 53.94)),
    (-1.824, 0.03, None),
    (6.797, 0.743, (1.713, 53.94)),  # 10
    (-6.273, 0.618, None),
    (-1.621, 0.24, (1.5352, 56.09)),
    (10.263, 0.13, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.0451, 1.3624e-03, -3.5739e-02, -3.6237e-02, 4.5063e-02, 2.9978e-02, -9.2293e-02, 4.9735e-02),
    3: (-4.4199, 4.9974e-03, -3.1384e-02, -7.1046e-02, 9.6317e-02, -4.5132e-02, -1.1922e-02, 1.7783e-02),
    4: (-3.3243, 5.7666e-02, 1.2143e-02, -3.4946e-02, 3.3441e-02, -3.7449e-03, -3.4561e-03, -1.495e-03),
    5: (0.0, -2.6558e-02, 7.6921e-03, 3.3098e-02, -3.6483e-02, 3.0563e-02, -2.1347e-02, 2.5846e-03),
    6: (0.0, -1.611e-01, 1.4013e-02, 4.3207e-02, -8.021e-02, 1.1271e-02, 6.9792e-02, -4.7489e-02),
    7: (0.0, -1.3523e-01, 4.5261e-02, -1.2304e-02, 4.1622e-03, 3.0341e-03, -1.1875e-03, 3.8397e-04),
    8: (1.8301, 4.5832e-02, -1.2082e-02, 1.7788e-02, 1.4492e-03, -1.7202e-03, -1.3466e-04, 4.6049e-04),
    9: (-3.6485, -4.1685e-02, 1.1978e-02, 7.0669e-03, -9.9246e-04, -1.5655e-04, 2.1685e-04, -8.316e-05),
    10: (0.0, -2.7e-02, 4.0722e-04, 2.9917e-04, -4.8653e-05, -1.3341e-05, 2.0929e-06, -2.7124e-06),
    11: (0.0, -3.4491e-03, 2.2081e-03, 4.6486e-04, -7.7272e-05, -3.3709e-05, -1.4668e-06, 1.098e-06),
    12: (-2.6545, -2.5279e-02, 6.4972e-03, 5.774e-04, -1.0416e-04, -1.4317e-05, -1.0555e-06, 5.915e-07),
    13: (4.6295, -1.7782e-02, 1.1184e-03, -3.4111e-05, -7.1311e-06, -3.2233e-06, 1.438e-08, 5.1611e-08),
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
