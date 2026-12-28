"""US10495851B2/embodiment-3: miniature camera lens, 6 elements, 4.027 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 4.027 / 2.1
HALF_FIELD = 36.505

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (2.6604, 0.281, (1.6713, 19.24)),
    (1.8653, 0.03, None),
    (2.0215, 0.552, (1.5441, 56.12)),
    (-10.8241, 0.564, None),  # 5
    (6.7075, 0.23, (1.6713, 19.24)),
    (3.3108, 0.138, None),
    (-4.8598, 0.23, (1.816, 46.62)),
    (-4.4689, 0.256, None),
    (-2.427, 1.135, (1.5352, 56.12)),  # 10
    (-1.0467, 0.03, None),
    (3.4948, 0.911, (1.5352, 56.12)),
    (1.0664, 0.822, None),
    (0.0, 0.13, (1.5168, 64.17)),
    (0.0, 0.722, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.6307, -5.8401e-02, 8.4395e-03, -3.9532e-02, 4.3144e-03, 1.7113e-02, -6.1345e-03, -8.1344e-04),
    3: (-7.0675, -3.8573e-02, -5.084e-02, 5.6481e-02, -4.9781e-03, -7.8516e-02, 9.0339e-02, -3.154e-02),
    4: (-6.1273, -2.554e-02, -1.0216e-02, 1.1641e-01, -6.3528e-02, -2.7319e-02, 4.4672e-02, -1.3215e-02),
    5: (96.682, -4.5502e-02, 6.4074e-02, -8.8823e-02, 9.1748e-02, 6.659e-02, -1.5664e-01, 7.1146e-02),
    6: (34.868, -2.4595e-01, -2.8993e-02, 4.8335e-02, 2.7993e-02, -7.0918e-02, 3.262e-02, -1.6258e-02),
    7: (-2.3799, -1.7868e-01, -5.715e-03, 2.4242e-02, 7.265e-03, -9.2961e-03, -9.9497e-04, 2.005e-03),
    8: (0.063397, 1.7877e-03, -2.1879e-02, 3.3984e-03, 3.639e-03, 2.5339e-04, -3.089e-04, 6.5166e-05),
    9: (-0.45897, 4.1127e-04, 7.4145e-03, -1.9279e-03, 7.7978e-04, 1.1997e-03, 6.5733e-05, -9.5354e-04),
    10: (-0.92738, 2.0842e-03, 1.7411e-02, -4.2539e-02, 1.3754e-03, 1.4846e-02, 4.1775e-03, -4.5861e-03),
    11: (-2.7447, -8.0122e-02, 2.1105e-02, -7.8499e-03, -3.1034e-04, 4.5704e-05, 2.3607e-04, 1.4018e-05),
    12: (0.049143, -5.2747e-02, 5.3284e-03, 8.5676e-04, -2.2932e-04, -1.7528e-05, 8.6659e-06, -6.15e-07),
    13: (-4.4363, -2.7467e-02, 6.2915e-03, -1.075e-03, 1.0681e-04, -3.6651e-06, -3.0798e-07, 2.7751e-08),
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
