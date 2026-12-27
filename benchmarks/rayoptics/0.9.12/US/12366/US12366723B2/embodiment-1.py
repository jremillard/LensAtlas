"""US12366723B2/embodiment-1: miniature camera lens, 7 elements, 6.694 mm, f/1.95. RayOptics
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
EPD = 6.694 / 1.95
HALF_FIELD = 42.495

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.662, None),  # 1: stop
    (2.478, 0.925, (1.5346, 55.69)),
    (10.831, 0.1, None),
    (12.404, 0.31, (1.67, 19.39)),
    (6.019, 0.48, None),  # 5
    (-15.981, 0.512, (1.5346, 55.69)),
    (-18.988, 0.032, None),
    (22.28, 0.38, (1.67, 19.39)),
    (75.968, 0.777, None),
    (-154.553, 0.429, (1.5661, 37.71)),  # 10
    (424.205, 0.393, None),
    (3.276, 0.572, (1.5438, 56.03)),
    (6.486, 1.005, None),
    (-9.086, 0.639, (1.5438, 56.03)),
    (3.913, 0.335, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.503, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.23507, -9.7264e-03, 3.28e-02, -6.7423e-02, 8.1923e-02, -6.17e-02, 2.9028e-02, -8.3032e-03, 1.3201e-03, -8.954e-05),
    3: (0.0, -2.8745e-03, -2.2231e-02, 5.2963e-02, -6.6165e-02, 5.1496e-02, -2.5329e-02, 7.6157e-03, -1.2708e-03, 8.954e-05),
    4: (0.0, -1.391e-02, 1.2271e-02, -9.3426e-03, 1.1943e-02, -1.0646e-02, 5.9671e-03, -2.0257e-03, 3.9204e-04, -3.3759e-05),
    5: (0.0, -1.2793e-03, 6.1047e-03, -3.785e-03, 1.3441e-02, -2.0592e-02, 1.7059e-02, -7.921e-03, 1.9631e-03, -1.9837e-04),
    6: (0.0, -9.2126e-03, -1.954e-02, 4.9198e-02, -7.5758e-02, 6.9119e-02, -3.8433e-02, 1.2558e-02, -2.1597e-03, 1.4573e-04),
    7: (0.0, -1.9245e-01, 4.4102e-01, -7.5498e-01, 8.8476e-01, -6.9763e-01, 3.6084e-01, -1.1741e-01, 2.1821e-02, -1.7668e-03),
    8: (0.0, -1.6766e-01, 3.0427e-01, -4.6714e-01, 5.0503e-01, -3.7487e-01, 1.8509e-01, -5.8238e-02, 1.0594e-02, -8.4668e-04),
    9: (0.0, -4.3456e-02, 3.394e-02, -4.697e-02, 4.6194e-02, -3.082e-02, 1.3383e-02, -3.6317e-03, 5.6113e-04, -3.7361e-05),
    10: (0.0, -1.8434e-02, 4.3169e-03, -3.3028e-03, 2.2993e-03, -1.2211e-03, 3.9091e-04, -7.2218e-05, 6.6915e-06, -2.1712e-07),
    11: (0.0, -4.5161e-02, 1.2858e-02, -2.6235e-03, 3.2466e-04, 3.3869e-05, -2.2284e-05, 3.762e-06, -2.8712e-07, 8.4556e-09),
    12: (-0.75207, -2.7004e-02, -3.748e-03, 8.814e-04, -1.3196e-04, 2.5608e-05, -3.2418e-06, 2.1978e-07, -7.5361e-09, 1.0379e-10),
    13: (0.0, 1.3544e-02, -1.4666e-02, 3.8955e-03, -6.4601e-04, 7.2884e-05, -5.557e-06, 2.7186e-07, -7.6116e-09, 9.1769e-11),
    14: (0.0, -5.5432e-02, 1.6574e-02, -2.7093e-03, 2.8795e-04, -2.0432e-05, 9.6149e-07, -2.8857e-08, 5.0096e-10, -3.8348e-12),
    15: (-19.847, -3.0781e-02, 6.7911e-03, -1.0392e-03, 1.073e-04, -7.4706e-06, 3.439e-07, -1.0029e-08, 1.6893e-10, -1.2625e-12),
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
