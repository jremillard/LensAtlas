"""US11982872B2/example-1: telephoto lens, 5 elements, 11.91 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 11.91 / 2.75
HALF_FIELD = 9.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.7286, 1.0, (1.589, 61.16)),  # 1
    (-12.4047, 0.09, None),
    (4.8463, 1.175, (1.614, 25.59)),
    (2.4104, 0.18, None),
    (2.4761, 0.492, (1.535, 55.69)),  # 5
    (3.0368, 0.3924, None),
    (0.0, 1.1143, None),  # 7: stop
    (115.6829, 1.4085, (1.614, 25.59)),
    (-13.8522, 0.4566, None),
    (-8.3631, 2.5107, (1.614, 25.59)),  # 10
    (-51.3686, 0.8835, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 2.5869, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 1.172553e-03, 6.165251e-05, -7.362972e-07, 2.976736e-06, -2.550669e-07, 4.686775e-09, 1.356543e-08, 0.0, 0.0),
    2: (0.0, -1.196175e-03, 7.431974e-03, -7.971779e-03, 4.817014e-03, -1.768869e-03, 4.04666e-04, -5.641832e-05, 4.400111e-06, -1.473147e-07),
    3: (0.0, -1.213192e-02, 8.825388e-03, -8.568307e-03, 4.624669e-03, -1.372474e-03, 1.995265e-04, -4.946437e-06, -2.059728e-06, 1.776412e-07),
    4: (0.0, -5.93452e-03, -6.662036e-02, 1.390197e-01, -1.601052e-01, 1.110389e-01, -4.759338e-02, 1.233568e-02, -1.77225e-03, 1.083285e-04),
    5: (0.0, 3.682235e-02, -1.243927e-01, 2.386784e-01, -2.640374e-01, 1.745877e-01, -7.112081e-02, 1.739765e-02, -2.331559e-03, 1.304023e-04),
    6: (0.0, 3.59702e-02, -7.263719e-02, 1.453465e-01, -1.819259e-01, 1.340509e-01, -6.110135e-02, 1.687075e-02, -2.578864e-03, 1.670938e-04),
    8: (0.0, 2.709334e-02, -2.341859e-02, 4.733509e-02, -7.314442e-02, 6.992674e-02, -4.212167e-02, 1.544621e-02, -3.146074e-03, 2.717825e-04),
    9: (0.0, 1.603121e-02, -1.354339e-02, 5.838272e-03, 8.114256e-03, -3.181937e-02, 4.011657e-02, -2.660776e-02, 9.229927e-03, -1.318486e-03),
    10: (32.24976, -8.411104e-03, 5.593797e-03, -4.709618e-02, 1.042907e-01, -1.275928e-01, 8.666163e-02, -2.940056e-02, 3.05672e-03, 4.296079e-04),
    11: (4.127572, -7.044432e-03, 1.047301e-03, -4.783909e-03, 8.614086e-03, -8.430702e-03, 4.862911e-03, -1.64638e-03, 3.022517e-04, -2.318667e-05),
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
