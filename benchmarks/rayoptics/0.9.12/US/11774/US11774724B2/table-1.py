"""US11774724B2/table-1: miniature camera lens, 9 elements, 7.554 mm, f/1.95. RayOptics 0.9.12.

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
EPD = 7.554 / 1.95
HALF_FIELD = 38.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.475, None),  # 1: stop
    (3.554, 0.421, (1.5444, 55.82)),
    (4.504, 0.142, None),
    (4.902, 0.719, (1.5444, 55.82)),
    (-68.315, 0.03, None),  # 5
    (5.851, 0.288, (1.661, 20.53)),
    (3.656, 0.966, None),
    (-43.538, 1.116, (1.5444, 55.82)),
    (-5.363, 0.091, None),
    (-9.378, 0.223, (1.5835, 30.27)),  # 10
    (96.81, 0.133, None),
    (-23.169, 0.792, (1.5444, 55.82)),
    (-17.119, 0.392, None),
    (6.789, 1.579, (1.5444, 55.82)),
    (9.724, 0.194, None),  # 15
    (5.206, 0.45, (1.5661, 37.71)),
    (5.284, 0.95, None),
    (4.802, 0.327, (1.5444, 55.82)),
    (2.261, 0.525, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.284, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.55312, -1.9612e-06, -2.0169e-04, -7.1666e-05, 2.1396e-04, -1.9188e-04, 9.2904e-05, -2.7195e-05, 4.5763e-06, -3.427e-07),
    3: (-1.2421, -4.4306e-03, -1.7932e-03, -4.5124e-04, 1.557e-03, -1.328e-03, 6.4315e-04, -1.811e-04, 2.8232e-05, -1.8941e-06),
    4: (2.5403, -7.4355e-03, -2.8484e-03, -9.6236e-04, 1.9778e-03, -1.5356e-03, 7.0172e-04, -1.847e-04, 2.6348e-05, -1.5761e-06),
    5: (-99.0, -1.9753e-03, -1.7335e-03, 9.0566e-04, -8.5794e-04, 5.7229e-04, -2.24e-04, 5.3305e-05, -7.4279e-06, 4.8841e-07),
    6: (-14.793, -9.4018e-03, 3.0189e-03, 4.9393e-04, -1.0629e-03, 6.8665e-04, -2.4051e-04, 4.6271e-05, -4.5035e-06, 1.7085e-07),
    7: (-6.0134, -3.7352e-03, 3.3732e-03, -1.8181e-04, -3.8509e-04, 2.7149e-04, -8.37e-05, 1.2564e-05, -6.6186e-07, -1.3774e-08),
    8: (99.0, -6.8684e-03, -1.5135e-03, -6.6812e-06, 5.3397e-05, -6.3654e-05, 3.0374e-05, -5.2933e-06, 2.4539e-07, 1.8559e-08),
    9: (3.4994, 1.4014e-02, -1.8339e-02, 7.6463e-03, -1.991e-03, 3.7969e-04, -5.5594e-05, 6.2502e-06, -4.9892e-07, 2.1748e-08),
    10: (-28.118, -8.5006e-03, -1.0071e-02, 5.1136e-03, -5.4464e-04, -1.753e-04, 6.6892e-05, -1.0139e-05, 7.9131e-07, -2.6078e-08),
    11: (74.078, -3.1318e-02, 1.3368e-02, -7.2587e-03, 3.279e-03, -8.883e-04, 1.4131e-04, -1.3073e-05, 6.5042e-07, -1.3275e-08),
    12: (17.258, -4.9501e-03, 9.4782e-03, -7.3264e-03, 2.8063e-03, -5.9492e-04, 7.1036e-05, -4.4074e-06, 1.0138e-07, 7.8196e-10),
    13: (16.814, -2.8506e-03, 3.9175e-03, -1.8977e-03, 4.086e-04, -3.5472e-05, -1.2654e-06, 4.8571e-07, -3.2911e-08, 7.0368e-10),
    14: (-3.482, -1.0495e-02, 1.4557e-03, -7.1891e-04, 1.6206e-04, -1.9992e-05, 5.0219e-07, 2.1832e-07, -3.1199e-08, 1.362e-09),
    15: (-39.622, 1.2334e-02, -4.0297e-03, 6.8248e-04, -8.1984e-05, 7.0338e-06, -4.2031e-07, 1.6732e-08, -4.0052e-10, 4.3163e-12),
    16: (0.10068, -7.1419e-05, -3.071e-03, 3.8226e-04, 6.5858e-07, -5.1906e-06, 6.0763e-07, -3.3231e-08, 9.1405e-10, -1.0209e-11),
    17: (-19.552, 1.1651e-02, -5.3923e-03, 8.8346e-04, -9.2925e-05, 6.6076e-06, -3.0806e-07, 8.9902e-09, -1.4925e-10, 1.0747e-12),
    18: (-63.825, -3.9967e-02, 8.0392e-03, -1.269e-03, 1.4159e-04, -1.004e-05, 4.4323e-07, -1.1865e-08, 1.7698e-10, -1.1323e-12),
    19: (-10.569, -1.8295e-02, 2.801e-03, -3.4269e-04, 3.2664e-05, -2.1621e-06, 9.2681e-08, -2.4314e-09, 3.5393e-11, -2.1907e-13),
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
