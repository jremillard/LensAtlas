"""US11513323B2/embodiment-2: miniature camera lens, 8 elements, 7.994 mm, f/1.95. RayOptics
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
EPD = 7.994 / 1.95
HALF_FIELD = 44.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.581, None),  # 1: stop
    (3.404, 0.825, (1.545, 55.81)),
    (4.519, 0.334, None),
    (8.961, 0.23, (1.6701, 19.39)),
    (7.446, 0.031, None),  # 5
    (7.885, 0.8, (1.545, 55.81)),
    (-11.916, 0.03, None),
    (14.748, 0.318, (1.6701, 19.39)),
    (10.017, 0.96, None),
    (95.2, 0.343, (1.661, 20.53)),  # 10
    (61.358, 0.753, None),
    (100.37, 0.806, (1.661, 20.53)),
    (2.201, 0.052, None),
    (1.603, 0.921, (1.6153, 25.94)),
    (12.347, 1.856, None),  # 15
    (-4.493, 0.543, (1.545, 55.81)),
    (22.635, 0.375, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.252, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.70302, 1.9167e-03, -3.1382e-03, 3.6737e-03, -2.9023e-03, 1.3815e-03, -4.0762e-04, 7.1848e-05, -6.8803e-06, 2.7234e-07),
    3: (-0.40958, -1.0278e-03, -1.0991e-03, -5.2211e-04, 1.7415e-04, -2.8985e-05, 3.0422e-05, -2.5987e-05, 8.5504e-06, -9.1427e-07),
    4: (13.172, -1.174e-02, -7.1922e-03, 3.6839e-03, -1.3644e-03, 7.2233e-04, -3.4004e-04, 9.7505e-05, -1.3984e-05, 7.3435e-07),
    5: (-26.65, 8.3942e-03, -2.0163e-02, 8.9347e-03, 1.5327e-03, -2.8686e-03, 1.0752e-03, -1.631e-04, 6.0012e-06, 4.8773e-07),
    6: (12.413, 4.9102e-03, -1.7706e-02, 9.1751e-03, 3.1504e-04, -2.5469e-03, 1.1199e-03, -2.1204e-04, 1.8208e-05, -5.5704e-07),
    7: (7.7272, -2.9709e-03, -9.5808e-03, 1.1216e-02, -7.3748e-03, 2.8765e-03, -6.9328e-04, 1.0233e-04, -8.3798e-06, 2.8653e-07),
    8: (38.901, 9.3306e-03, -1.2487e-02, 1.1499e-02, -6.5627e-03, 2.1906e-03, -3.9857e-04, 3.2316e-05, 7.0439e-08, -1.22e-07),
    9: (9.2341, 8.3797e-03, -3.9926e-03, 1.1874e-03, 4.2263e-04, -6.611e-04, 3.0528e-04, -6.993e-05, 8.0658e-06, -3.7799e-07),
    10: (-215.46, -3.6837e-03, -8.7074e-03, 2.8139e-03, 7.0722e-04, -1.1763e-03, 5.234e-04, -1.2052e-04, 1.4469e-05, -7.1548e-07),
    11: (54.097, 2.0175e-03, -1.4063e-02, 7.0568e-03, -2.1815e-03, 3.2391e-04, 6.9957e-06, -1.0664e-05, 1.5208e-06, -7.0404e-08),
    12: (-99.0, 1.2403e-02, -1.0982e-02, 5.2464e-03, -1.8863e-03, 4.6677e-04, -7.7855e-05, 8.2523e-06, -4.987e-07, 1.3028e-08),
    13: (-25.028, -1.3266e-02, 3.921e-03, -1.0414e-03, 1.8371e-04, -2.2085e-05, 1.7146e-06, -8.1243e-08, 2.1421e-09, -2.4187e-11),
    14: (-11.642, 8.1302e-03, -5.3489e-03, 1.6986e-03, -4.2646e-04, 6.8146e-05, -6.6908e-06, 3.9129e-07, -1.2464e-08, 1.6608e-10),
    15: (5.5663, 4.266e-03, -9.4636e-04, -1.7765e-04, 4.5485e-05, -4.812e-06, 3.1036e-07, -1.2594e-08, 2.9294e-10, -2.9566e-12),
    16: (-0.69164, -6.3076e-03, 7.4371e-04, -4.1171e-05, 3.2358e-06, -2.2932e-07, 9.813e-09, -2.3802e-10, 3.0575e-12, -1.6255e-14),
    17: (10.624, -8.6776e-03, 1.1026e-03, -1.6311e-04, 1.6157e-05, -9.6715e-07, 3.4976e-08, -7.502e-10, 8.8034e-12, -4.3622e-14),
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
