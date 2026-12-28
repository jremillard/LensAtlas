"""US10353170B2/embodiment-2: miniature camera lens, 6 elements, 4.327 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.327 / 2.2
HALF_FIELD = 42.02

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (2.009, 0.456, (1.741, 52.64)),
    (6.748, 0.05, None),
    (7.029, 0.27, (1.6448, 22.44)),
    (3.144, 0.38, None),  # 5
    (-13.783, 0.659, (1.713, 53.87)),
    (-4.31, 0.379, None),
    (-3.942, 0.31, (1.6355, 23.97)),
    (-10.919, 0.414, None),
    (3.094, 0.563, (1.5352, 56.12)),  # 10
    (-31.586, 0.755, None),
    (-1.498, 0.25, (1.5352, 56.12)),
    (-8.794, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.14, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.60364, -2.3016e-03, -6.6131e-03, -2.2123e-02, -3.3976e-03, -8.7672e-03, 8.7055e-03, -7.006e-03),
    3: (6.6353, -1.323e-01, 8.551e-02, -3.3016e-02, -3.0013e-02, 9.2586e-03, 2.7461e-03, -2.5613e-03),
    4: (30.85, -1.5084e-01, 1.945e-01, -5.5854e-02, -2.6574e-02, 9.8872e-03, 1.2614e-02, -8.898e-03),
    5: (5.7678, -2.7061e-02, 6.9714e-02, -2.9423e-02, 1.6989e-02, -3.4552e-02, 4.2547e-02, -1.7323e-02),
    6: (0.0, -5.2739e-02, -1.5544e-02, -1.0662e-02, -9.7953e-03, 3.6249e-02, -1.9761e-02, 1.6448e-02),
    7: (-23.933, -6.6395e-02, -1.4492e-02, 1.0448e-02, 6.4139e-03, -1.3012e-02, 9.3054e-03, -1.1911e-03),
    8: (-41.587, -1.2596e-01, 7.3525e-02, -1.3336e-02, -3.3343e-04, 2.3658e-03, -1.2856e-03, 1.3456e-04),
    9: (-115.8, -1.1674e-01, 5.9722e-02, -1.4311e-03, -2.1728e-03, -3.2763e-04, 1.1367e-04, -2.438e-07),
    10: (-3.4257, -6.7376e-02, 2.4512e-03, 6.6886e-04, -1.2013e-03, 6.3812e-04, -1.7582e-04, 1.2725e-05),
    11: (0.0, 1.6526e-02, -2.7755e-02, 9.0328e-03, -1.58e-03, 1.6329e-04, -1.6998e-05, 1.2059e-06),
    12: (-1.7532, 2.2083e-02, -1.5725e-02, 5.8152e-03, -9.9043e-04, 8.9645e-05, -4.2292e-06, 8.4331e-08),
    13: (-9.2024, 4.6445e-03, -8.2939e-03, 2.6545e-03, -5.1151e-04, 5.274e-05, -2.6533e-06, 5.9994e-08),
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
