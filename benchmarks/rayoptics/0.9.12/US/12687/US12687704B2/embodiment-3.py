"""US12687704B2/embodiment-3: miniature camera lens, 7 elements, 8.549 mm, f/1.75. RayOptics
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
EPD = 8.549 / 1.75
HALF_FIELD = 42.39

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.118, None),  # 1: stop
    (3.516, 1.577, (1.4959, 81.65)),
    (10.384, 0.296, None),
    (13.588, 0.281, (1.67, 19.39)),
    (10.437, 0.656, None),  # 5
    (-103.436, 0.33, (1.67, 19.39)),
    (25.856, 0.057, None),
    (23.857, 0.75, (1.5444, 55.82)),
    (-223.72, 0.859, None),
    (13.321, 0.534, (1.5661, 37.71)),  # 10
    (8.657, 0.253, None),
    (4.676, 0.654, (1.5444, 55.82)),
    (-63.717, 1.013, None),
    (4.304, 0.707, (1.5346, 55.69)),
    (2.091, 0.518, None),  # 15
    (0.0, 0.31, (1.5168, 64.17)),
    (0.0, 1.552, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (0.22783, -1.8289e-03, 3.71e-03, -4.5813e-03, 3.0158e-03, -1.1727e-03, 2.7786e-04, -3.9496e-05, 3.0994e-06, -1.0331e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.62289, -1.0573e-03, -2.26e-03, 3.6387e-03, -2.949e-03, 1.3954e-03, -4.0127e-04, 6.8829e-05, -6.3975e-06, 2.4502e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-17.682, -4.3018e-03, 1.6703e-03, -1.4387e-03, 1.3462e-03, -7.1597e-04, 2.2447e-04, -4.1415e-05, 4.3377e-06, -2.0168e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-0.8995, -4.3864e-03, 3.0552e-03, -3.9241e-03, 3.8286e-03, -2.2812e-03, 8.3001e-04, -1.8016e-04, 2.1463e-05, -1.0679e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-11.451, -4.7663e-03, -5.1338e-03, 2.0734e-03, -1.2858e-03, 6.0229e-04, -1.9471e-04, 3.8209e-05, -3.7486e-06, 1.325e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-44.994, 5.3339e-03, -1.4019e-02, 6.6131e-03, -2.4469e-03, 6.7928e-04, -1.2706e-04, 1.4278e-05, -6.9995e-07, -1.4773e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-9.997, -6.6597e-04, -8.0679e-03, 1.7937e-03, 5.4468e-04, -4.3485e-04, 1.3277e-04, -2.3331e-05, 2.2792e-06, -9.4468e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (1006.5, -1.1543e-02, 1.6325e-03, -1.6861e-03, 8.8332e-04, -2.6838e-04, 5.1319e-05, -5.9598e-06, 3.6034e-07, -7.4184e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (3.4803, -1.631e-02, 1.3735e-03, 3.0523e-03, -2.2625e-03, 7.3351e-04, -7.9474e-05, -3.015e-05, 1.5568e-05, -3.5221e-06, 4.8629e-07, -4.3205e-08, 2.4161e-09, -7.7445e-11, 1.0844e-12),
    11: (-2.0701, -2.0072e-02, -1.5935e-02, 1.5136e-02, -7.3118e-03, 2.4202e-03, -5.8266e-04, 1.0333e-04, -1.3514e-05, 1.2972e-06, -9.0101e-08, 4.4007e-09, -1.4314e-10, 2.7806e-12, -2.4381e-14),
    12: (-0.90837, 3.0978e-02, -2.2909e-02, 9.6701e-03, -3.3612e-03, 8.6951e-04, -1.6116e-04, 2.1309e-05, -2.0235e-06, 1.387e-07, -6.8321e-09, 2.3679e-10, -5.5e-12, 7.7044e-14, -4.9278e-16),
    13: (120.22, 4.5913e-02, -7.0545e-03, -2.1859e-03, 1.1686e-03, -2.647e-04, 3.7888e-05, -3.784e-06, 2.7505e-07, -1.4788e-08, 5.8545e-10, -1.6627e-11, 3.2029e-13, -3.7388e-15, 1.9892e-17),
    14: (-1.4398, -4.9403e-02, 7.6493e-03, -1.1371e-03, 1.4718e-04, -1.2013e-05, 4.646e-07, 7.5632e-09, -1.916e-09, 1.1039e-10, -3.6033e-12, 7.3592e-14, -9.283e-16, 6.5709e-18, -1.9645e-20),
    15: (-1.0104, -6.5428e-02, 1.4678e-02, -2.9562e-03, 4.6762e-04, -5.5096e-05, 4.7645e-06, -3.0153e-07, 1.3944e-08, -4.6848e-10, 1.1276e-11, -1.8904e-13, 2.0927e-15, -1.3728e-17, 4.0356e-20),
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
