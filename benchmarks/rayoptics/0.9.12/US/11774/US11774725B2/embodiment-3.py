"""US11774725B2/embodiment-3: miniature camera lens, 6 elements, 7.892 mm, f/2. RayOptics 0.9.12.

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
EPD = 7.892 / 2
HALF_FIELD = 23.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.025, None),  # 1: stop
    (2.205, 1.412, (1.5267, 76.6)),
    (-205.718, 0.196, None),
    (26.322, 0.321, (1.5661, 37.71)),
    (11.93, 0.368, None),  # 5
    (-4.501, 0.368, (1.6153, 25.94)),
    (16.169, 0.391, None),
    (7.817, 0.32, (1.67, 19.39)),
    (16.097, 1.574, None),
    (131.83, 0.33, (1.5444, 55.82)),  # 10
    (6.761, 0.148, None),
    (-87.365, 0.925, (1.6701, 19.39)),
    (436.824, 0.25, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.677, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -2.2473e-03, 3.9553e-04, -1.952e-03, 2.1242e-03, -1.5168e-03, 6.4181e-04, -1.6276e-04, 2.227e-05, -1.2886e-06),
    3: (99.0, 5.1161e-03, -6.7191e-04, -8.5498e-04, 3.7453e-04, -7.5663e-05, 8.9216e-06, -6.1661e-07, 2.2822e-08, -3.4651e-10),
    4: (95.764, 1.0351e-02, 7.2409e-03, -1.9299e-03, -1.3538e-03, 2.6209e-03, -1.7217e-03, 6.3402e-04, -1.193e-04, 8.7968e-06),
    5: (18.861, 3.8414e-03, 1.614e-02, 8.2512e-03, -2.6701e-02, 3.1575e-02, -2.0205e-02, 6.658e-03, -7.3415e-04, -7.4375e-05),
    6: (7.2704, 2.5096e-02, 5.8801e-02, -7.6895e-02, 6.913e-02, -4.5668e-02, 2.1039e-02, -6.01e-03, 9.0682e-04, -5.3349e-05),
    7: (-98.728, -1.1886e-02, 7.9664e-02, -1.1017e-01, 1.1787e-01, -1.0748e-01, 6.9783e-02, -2.8666e-02, 6.3895e-03, -5.7498e-04),
    8: (18.389, -1.1675e-01, -2.3115e-03, 7.5929e-02, -2.0159e-01, 2.7074e-01, -2.2729e-01, 1.1692e-01, -3.4307e-02, 4.446e-03),
    9: (-98.538, -6.8022e-02, -1.0446e-02, 6.143e-02, -1.1242e-01, 1.1827e-01, -7.5724e-02, 2.8848e-02, -5.8434e-03, 4.7699e-04),
    10: (99.0, -4.6121e-02, -1.3629e-02, 1.2305e-02, -3.8383e-03, 6.3842e-04, -5.4445e-05, 1.7427e-06, 3.5988e-08, -2.6112e-09),
    11: (4.5586, -2.6432e-02, -1.5858e-02, 1.1597e-02, -4.5995e-03, 1.0928e-03, -1.5543e-04, 1.2792e-05, -5.5598e-07, 9.8229e-09),
    12: (-99.0, -5.3177e-03, 3.3849e-03, -2.2446e-03, 4.2165e-04, -3.6436e-05, 1.6911e-06, -4.3704e-08, 5.9455e-10, -3.3306e-12),
    13: (-99.0, -2.6111e-02, 5.7311e-03, -6.1357e-04, -1.0065e-04, 2.6374e-05, -8.8024e-07, -2.7576e-07, 3.2541e-08, -1.0731e-09),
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
