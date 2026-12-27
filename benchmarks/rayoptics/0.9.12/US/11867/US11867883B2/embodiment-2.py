"""US11867883B2/embodiment-2: miniature camera lens, 6 elements, 3.715 mm, f/2.31. RayOptics
0.9.12.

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
EPD = 3.715 / 2.31
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.259, 0.505, (1.5444, 55.82)),
    (18.884, 0.06, None),
    (-6.969, 0.2, (1.67, 19.39)),
    (9.115, 0.25, None),  # 5
    (-25.744, 0.32, (1.5444, 55.82)),
    (15.134, 0.12, None),
    (4.009, 0.23, (1.6153, 25.94)),
    (3.722, 0.329, None),
    (11.284, 0.386, (1.5444, 55.82)),  # 10
    (-2.821, 0.371, None),
    (18.912, 0.538, (1.5346, 55.69)),
    (1.336, 0.2, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.532, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.76035, 4.1429e-02, 1.4646e-01, -9.1305e-01, 3.8098e+00, -9.926e+00, 1.5349e+01, -1.3271e+01, 4.9632e+00, -2.848e-01),
    3: (-8.3665, 3.966e-02, -3.4217e-01, 2.4895e+00, -1.5222e+01, 5.5135e+01, -1.1881e+02, 1.5e+02, -1.0311e+02, 2.99e+01),
    4: (-92.482, 1.6607e-01, -5.5449e-01, 3.5968e+00, -1.8832e+01, 6.5391e+01, -1.3806e+02, 1.7225e+02, -1.1655e+02, 3.2914e+01),
    5: (79.553, 1.5945e-01, 1.3334e-01, -2.9531e+00, 2.1866e+01, -9.2047e+01, 2.47e+02, -4.0652e+02, 3.7365e+02, -1.4516e+02),
    6: (99.5, -1.2771e-01, 2.4201e-01, -3.607e+00, 1.9769e+01, -7.0661e+01, 1.6269e+02, -2.2892e+02, 1.7738e+02, -5.5996e+01),
    7: (31.729, -3.4173e-01, 1.3742e+00, -5.6186e+00, 1.4259e+01, -2.3593e+01, 2.2443e+01, -7.9653e+00, -3.7309e+00, 3.1085e+00),
    8: (14.6, -6.8019e-01, 1.8864e+00, -5.071e+00, 1.0582e+01, -1.7123e+01, 1.988e+01, -1.577e+01, 7.7935e+00, -1.8636e+00),
    9: (5.0058, -5.6875e-01, 1.1415e+00, -2.4568e+00, 4.4786e+00, -6.194e+00, 5.9837e+00, -3.7261e+00, 1.3307e+00, -2.0564e-01),
    10: (-46.841, -9.9161e-02, -1.8697e-01, 8.7897e-01, -2.245e+00, 3.2269e+00, -2.8854e+00, 1.5463e+00, -4.4014e-01, 5.0202e-02),
    11: (-5.2547, -9.3277e-02, 8.7294e-02, 1.1436e-01, -2.8614e-01, 1.8763e-01, -2.989e-02, -1.6135e-02, 7.2484e-03, -8.434e-04),
    12: (-66.051, -6.0329e-01, 6.6786e-01, -4.3348e-01, 1.8793e-01, -5.4866e-02, 1.059e-02, -1.2931e-03, 9.0428e-05, -2.7605e-06),
    13: (-9.417, -2.1809e-01, 1.8076e-01, -1.0152e-01, 3.7939e-02, -9.4793e-03, 1.5423e-03, -1.555e-04, 8.8203e-06, -2.1614e-07),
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
