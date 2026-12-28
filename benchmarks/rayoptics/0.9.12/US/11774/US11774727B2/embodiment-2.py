"""US11774727B2/embodiment-2: miniature camera lens, 8 elements, 6.764 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 6.764 / 2.8
HALF_FIELD = 26.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.007, None),  # 1: stop
    (1.656, 0.736, (1.5444, 55.82)),
    (36.409, 0.03, None),
    (10.448, 0.23, (1.67, 19.39)),
    (22.692, 0.076, None),  # 5
    (-8.391, 0.23, (1.5444, 55.82)),
    (4.764, 0.12, None),
    (8.382, 0.23, (1.5444, 55.82)),
    (-7.575, 0.03, None),
    (-4.192, 0.246, (1.661, 20.53)),  # 10
    (7.648, 0.084, None),
    (8.604, 1.154, (1.67, 19.39)),
    (10.324, 0.13, None),
    (-23.147, 0.468, (1.5444, 55.82)),
    (9.606, 0.394, None),  # 15
    (12.472, 1.8, (1.5844, 28.22)),
    (14.352, 0.201, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.713, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.36434, 1.1524e-02, -3.1951e-04, 2.0009e-02, -7.3074e-02, 1.5951e-01, -2.1746e-01, 1.7885e-01, -8.1702e-02, 1.5992e-02),
    3: (-74.937, -7.2624e-02, 2.4975e-01, -3.5062e-01, -1.787e-01, 1.3873e+00, -2.1561e+00, 1.675e+00, -6.7781e-01, 1.1629e-01),
    4: (37.233, -7.4038e-02, 2.4661e-01, -2.2148e-01, -4.7822e-01, 1.5813e+00, -1.8159e+00, 9.4831e-01, -1.809e-01, -5.1714e-03),
    5: (-99.0, 3.0842e-03, -1.7703e-01, 1.1817e+00, -3.3584e+00, 5.2197e+00, -4.4353e+00, 1.7523e+00, -9.5492e-02, -8.3278e-02),
    6: (-38.842, 5.5262e-02, -6.5385e-01, 3.1097e+00, -8.8066e+00, 1.6077e+01, -1.9021e+01, 1.4278e+01, -6.2303e+00, 1.2164e+00),
    7: (-55.094, 1.3538e-01, -8.1373e-01, 3.2774e+00, -9.9641e+00, 2.0857e+01, -2.8975e+01, 2.5213e+01, -1.2215e+01, 2.4801e+00),
    8: (-99.0, -2.4502e-02, -3.9038e-01, 2.1303e+00, -8.4965e+00, 2.1439e+01, -3.3752e+01, 3.108e+01, -1.4669e+01, 2.5271e+00),
    9: (53.916, -1.8047e-01, 7.805e-01, 4.1962e-01, -1.7732e+01, 7.3707e+01, -1.4926e+02, 1.6462e+02, -9.4138e+01, 2.1714e+01),
    10: (-17.234, -9.9111e-02, 8.3309e-01, -1.5754e+00, -7.8719e+00, 4.6873e+01, -1.0571e+02, 1.2342e+02, -7.3667e+01, 1.772e+01),
    11: (-2.9653, -1.0535e-01, 4.872e-01, -2.2039e+00, 5.9273e+00, -9.5271e+00, 9.5075e+00, -5.7514e+00, 1.915e+00, -2.6759e-01),
    12: (43.867, -2.232e-01, 2.853e-01, -8.1552e-01, 1.8524e+00, -2.6351e+00, 2.453e+00, -1.4852e+00, 5.2319e-01, -8.0008e-02),
    13: (36.637, -6.4695e-02, 6.8403e-02, -5.3383e-02, 5.5914e-02, -4.9193e-02, 2.7552e-02, -9.1569e-03, 1.6379e-03, -1.2085e-04),
    14: (-38.98, -6.6562e-02, 1.381e-01, -1.3447e-01, 9.2166e-02, -4.9354e-02, 1.9778e-02, -5.175e-03, 7.5658e-04, -4.6326e-05),
    15: (-99.0, -5.4331e-02, 1.0847e-01, -9.1687e-02, 4.5325e-02, -1.4552e-02, 3.0856e-03, -4.185e-04, 3.2907e-05, -1.1386e-06),
    16: (-13.113, -5.6607e-02, 3.985e-02, -1.7607e-02, 5.5935e-03, -1.2953e-03, 2.1188e-04, -2.3047e-05, 1.4693e-06, -4.0884e-08),
    17: (-2.7835, -2.5232e-02, 4.5128e-03, -5.355e-04, -1.03e-04, 6.0743e-05, -1.284e-05, 1.4561e-06, -8.6645e-08, 2.0851e-09),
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
