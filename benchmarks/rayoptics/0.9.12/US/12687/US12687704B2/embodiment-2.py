"""US12687704B2/embodiment-2: miniature camera lens, 7 elements, 8.188 mm, f/1.75. RayOptics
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
EPD = 8.188 / 1.75
HALF_FIELD = 43.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.094, None),  # 1: stop
    (3.464, 1.176, (1.4959, 81.65)),
    (9.954, 0.37, None),
    (10.013, 0.348, (1.67, 19.39)),
    (8.024, 0.678, None),  # 5
    (-70.438, 0.309, (1.67, 19.39)),
    (19.795, 0.051, None),
    (11.954, 0.623, (1.5444, 55.82)),
    (-24.003, 1.121, None),
    (13.807, 0.572, (1.5661, 37.71)),  # 10
    (7.347, 0.295, None),
    (5.039, 0.665, (1.5444, 55.82)),
    (-18.296, 1.261, None),
    (15.199, 0.468, (1.5346, 55.69)),
    (2.534, 0.722, None),  # 15
    (0.0, 0.31, (1.5168, 64.17)),
    (0.0, 0.769, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-0.042208, -1.6122e-03, 3.9328e-03, -4.6162e-03, 3.0053e-03, -1.167e-03, 2.7717e-04, -3.9503e-05, 3.1089e-06, -1.04e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.22571, -1.991e-03, -2.2869e-03, 3.6761e-03, -2.9677e-03, 1.4127e-03, -4.0421e-04, 6.8943e-05, -6.4657e-06, 2.5586e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-4.5728, -6.1343e-03, 2.1569e-03, -1.8866e-03, 1.7082e-03, -8.3612e-04, 2.5033e-04, -4.4797e-05, 4.4205e-06, -1.878e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-1.1498, -3.8384e-03, 2.7214e-03, -3.7679e-03, 3.8901e-03, -2.2988e-03, 8.3164e-04, -1.8016e-04, 2.149e-05, -1.0863e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (489.84, -3.8953e-03, -5.0691e-03, 2.0165e-03, -1.4434e-03, 7.0132e-04, -2.1566e-04, 3.983e-05, -3.912e-06, 1.5903e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-996.96, 3.3091e-03, -1.3185e-02, 6.5869e-03, -2.4534e-03, 6.8011e-04, -1.2835e-04, 1.4192e-05, -6.4943e-07, -2.0455e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-313.54, 8.3994e-04, -8.5788e-03, 2.5842e-03, 4.1848e-04, -4.5706e-04, 1.3523e-04, -2.1391e-05, 1.8231e-06, -6.5864e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (87.957, -1.1167e-02, 2.0126e-03, -1.732e-03, 9.0242e-04, -2.7298e-04, 5.1441e-05, -5.9221e-06, 3.637e-07, -8.8617e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (1.4362, -1.9535e-02, 1.6385e-03, 3.0197e-03, -2.2661e-03, 7.3367e-04, -7.9464e-05, -3.0147e-05, 1.5567e-05, -3.522e-06, 4.8628e-07, -4.3206e-08, 2.416e-09, -7.7444e-11, 1.0848e-12),
    11: (-2.9253, -2.0261e-02, -1.621e-02, 1.5114e-02, -7.307e-03, 2.42e-03, -5.8265e-04, 1.0333e-04, -1.3514e-05, 1.2972e-06, -9.0101e-08, 4.4007e-09, -1.4314e-10, 2.7806e-12, -2.4377e-14),
    12: (-1.1994, 3.1177e-02, -2.2867e-02, 9.6614e-03, -3.3611e-03, 8.6953e-04, -1.6116e-04, 2.1309e-05, -2.0235e-06, 1.3871e-07, -6.8321e-09, 2.3679e-10, -5.5e-12, 7.7045e-14, -4.928e-16),
    13: (-124.44, 4.5741e-02, -7.0507e-03, -2.184e-03, 1.1684e-03, -2.6471e-04, 3.7889e-05, -3.7841e-06, 2.7507e-07, -1.4789e-08, 5.8548e-10, -1.6627e-11, 3.2028e-13, -3.7386e-15, 1.9904e-17),
    14: (-0.022695, -4.7784e-02, 7.6976e-03, -1.1391e-03, 1.4717e-04, -1.2012e-05, 4.6461e-07, 7.5633e-09, -1.916e-09, 1.1039e-10, -3.6033e-12, 7.3591e-14, -9.283e-16, 6.5708e-18, -1.9643e-20),
    15: (-0.99402, -6.3417e-02, 1.4606e-02, -2.9554e-03, 4.6757e-04, -5.5096e-05, 4.7645e-06, -3.0153e-07, 1.3944e-08, -4.6848e-10, 1.1276e-11, -1.8904e-13, 2.0927e-15, -1.3729e-17, 4.0357e-20),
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
