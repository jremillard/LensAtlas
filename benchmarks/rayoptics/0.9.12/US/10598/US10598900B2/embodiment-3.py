"""US10598900B2/embodiment-3: miniature camera lens, 6 elements, 3.996 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.996 / 2.2
HALF_FIELD = 44.96

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.15, None),  # 1: stop
    (3.425, 0.26, (1.64, 60.08)),
    (8.115, 0.03, None),
    (1.701, 0.238, (1.6713, 19.24)),
    (1.599, 0.398, None),  # 5
    (-20.118, 0.23, (1.6713, 19.24)),
    (7.849, 0.05, None),
    (4.332, 0.636, (1.5352, 56.09)),
    (-5.529, 0.793, None),
    (11.701, 0.514, (1.5352, 56.09)),  # 10
    (-2.526, 0.902, None),
    (-1.734, 0.3, (1.5352, 56.09)),
    (6.679, 0.145, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (3.3321, 5.6908e-02, -2.8906e-02, 3.7481e-02, 1.606e-02, -1.0618e-02, 1.9718e-02, 0.0),
    3: (-128.32, 5.6693e-02, -1.3229e-02, 5.5291e-02, 3.1572e-02, -2.4816e-02, -3.2351e-02, 7.0309e-02),
    4: (-1.3209, -1.0433e-01, 1.9706e-02, 2.176e-02, -2.5576e-02, -9.4703e-04, 8.1603e-03, -4.6293e-03),
    5: (0.0, -1.1774e-01, -1.9649e-02, 1.4323e-02, -5.899e-03, -7.5742e-03, -1.9695e-03, 2.281e-04),
    6: (0.0, -2.805e-02, -1.7135e-02, -7.952e-03, -2.0506e-04, -3.9491e-05, 3.0573e-05, 3.4037e-03),
    7: (35.783, -6.9149e-02, 1.5676e-02, 7.2163e-03, -1.3555e-02, 5.3292e-03, -1.2808e-03, 0.0),
    8: (-4.0096, -7.9174e-02, 4.0319e-02, -3.7601e-03, -7.9796e-04, 6.5868e-04, -2.6308e-04, 1.8212e-04),
    9: (-5.6493, -5.841e-02, -7.2864e-03, -4.9873e-04, 2.4374e-03, -9.6439e-04, 2.2303e-04, 4.6933e-04),
    10: (36.268, -2.6743e-02, 5.2179e-03, -3.7022e-03, 1.2997e-04, -3.0502e-06, 7.3089e-06, -1.4437e-06),
    11: (-0.4577, 2.6452e-02, 6.7458e-03, -2.1442e-03, 2.2058e-04, -5.8813e-06, -3.6707e-07, 4.9676e-08),
    12: (-3.1339, -3.0696e-02, 6.965e-03, 8.9448e-05, -6.8246e-05, -5.8263e-06, 1.3942e-06, -5.3748e-08),
    13: (3.4265, -2.7461e-02, 2.9156e-03, -2.3769e-04, 6.112e-06, -4.7059e-06, 8.1699e-07, -4.112e-08),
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
