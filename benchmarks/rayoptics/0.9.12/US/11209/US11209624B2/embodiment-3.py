"""US11209624B2/embodiment-3: miniature camera lens, 6 elements, 3.837 mm, f/2.04. RayOptics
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
EPD = 3.837 / 2.04
HALF_FIELD = 40.085

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.876, 0.325, (1.5449, 55.93)),
    (2.71, 0.096, None),
    (3.831, 0.538, (1.5449, 55.93)),
    (-4.615, 0.03, None),  # 5
    (3.215, 0.22, (1.6713, 19.24)),
    (1.701, 0.48, None),
    (107.141, 0.313, (1.651, 21.51)),
    (11.99, 0.3, None),
    (-7.823, 0.614, (1.5449, 55.93)),  # 10
    (-1.213, 0.459, None),
    (-8.888, 0.456, (1.5449, 55.93)),
    (1.565, 0.736, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0382, -9.2418e-03, -3.9236e-02, 1.573e-03, -1.522e-02, -2.2662e-02, 1.3887e-02, 3.9666e-03),
    3: (-3.3088, -1.9265e-02, -4.035e-02, -2.9544e-02, -6.5107e-03, 9.5505e-03, 8.7858e-03, -1.9289e-03),
    4: (-1.517, 9.1929e-04, 6.1079e-03, -1.4338e-02, 1.0204e-02, 1.0893e-02, 2.5191e-03, -6.2888e-03),
    5: (-89.659, -4.2375e-02, 6.1889e-03, 1.2313e-02, 1.3517e-03, -1.071e-04, -3.6345e-03, -1.0933e-03),
    6: (0.0, -8.6897e-02, -4.289e-03, -1.8976e-03, -3.9705e-03, 7.9776e-03, 1.268e-02, -9.9575e-03),
    7: (-8.188, 4.3139e-02, -2.1429e-02, -1.717e-02, 2.4768e-02, 1.0383e-02, -1.6747e-02, 6.2914e-03),
    8: (0.0, -1.5403e-01, 7.1396e-02, 1.1748e-02, -1.7804e-02, 7.7078e-04, 9.6881e-03, -5.9674e-03),
    9: (0.0, -1.7776e-01, 5.9979e-02, -1.0839e-02, 2.241e-03, 3.0866e-03, 5.7631e-04, -1.1431e-03),
    10: (0.0, -5.9311e-02, -1.5903e-02, 7.2843e-03, -1.5764e-03, -3.307e-04, 3.3543e-04, -2.0958e-04),
    11: (-3.2964, -4.2158e-02, 1.7686e-02, -2.6583e-03, -1.038e-03, 4.3348e-07, 4.0378e-05, 1.6514e-05),
    12: (0.0, -2.0022e-02, 2.3488e-03, 2.092e-04, 3.2463e-07, -2.5419e-06, -6.1203e-07, 6.9659e-08),
    13: (-7.7396, -3.1324e-02, 5.4892e-03, -7.1898e-04, 2.4088e-05, 1.9437e-06, -1.2115e-07, 5.7352e-10),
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
