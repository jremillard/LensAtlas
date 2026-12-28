"""US11947189B2/table-5: miniature camera lens, 9 elements, 5.45 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.45 / 1.9
HALF_FIELD = 38.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.252, None),  # 1: stop
    (4.386, 0.315, (1.5444, 55.82)),
    (2.012, 0.102, None),
    (1.669, 0.565, (1.5444, 55.82)),
    (5.903, 0.149, None),  # 5
    (5.034, 0.507, (1.64, 23.54)),
    (2.832, 0.136, None),
    (4.985, 0.608, (1.5444, 55.82)),
    (-110.713, 0.39, None),
    (27.725, 0.497, (1.5444, 55.82)),  # 10
    (-136.29, 0.06, None),
    (3.771, 0.319, (1.5444, 55.82)),
    (4.15, 0.31, None),
    (-3.36, 0.22, (1.64, 23.54)),
    (-3.887, 0.055, None),  # 15
    (2.663, 0.949, (1.5444, 55.82)),
    (5.217, 0.807, None),
    (9.97, 0.499, (1.5346, 55.69)),
    (2.425, 0.634, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.246, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.6681, -1.1564e-02, 8.0496e-03, 3.8284e-03, -2.0391e-03, 4.8696e-04, -4.5804e-05, 9.0782e-06),
    3: (-9.4903, -3.2095e-02, 1.7521e-02, 5.362e-03, -9.5843e-04, -5.9348e-04, 1.9581e-05, 9.9083e-05),
    4: (-4.5063, -2.5547e-02, 1.3284e-02, -2.2554e-03, -7.3932e-04, 8.5762e-05, 1.3788e-04, -9.2864e-05),
    5: (-45.971, -3.2794e-02, 4.1481e-02, -3.1996e-02, 1.1006e-02, -1.4176e-03, -2.531e-05, -4.0152e-05),
    6: (-92.041, -5.2908e-02, 5.2266e-02, -3.0379e-02, 8.5406e-03, -1.6642e-03, 6.5791e-04, -1.4599e-04),
    7: (-29.434, 7.0705e-03, -1.4616e-02, 2.3992e-02, -1.6379e-02, 4.1577e-03, 4.0176e-05, -1.1394e-04),
    8: (-75.94, -7.4546e-04, -1.7893e-03, 8.15e-03, -4.0157e-03, -2.0106e-04, 6.116e-04, -1.1552e-04),
    9: (1000.0, -1.7682e-02, 5.8386e-03, -6.5565e-03, 1.6369e-03, 2.3358e-04, -1.7204e-04, 1.9487e-05),
    10: (247.59, -5.2003e-03, -4.3619e-04, 1.0112e-03, -1.7041e-03, -5.0549e-05, 1.6316e-04, -2.7665e-05),
    11: (1000.0, -4.041e-02, 5.4682e-03, -1.0858e-03, -3.8392e-04, -4.2324e-05, 1.9551e-05, 5.0524e-06),
    12: (-69.479, -4.1343e-03, -1.7481e-02, 1.0009e-04, 4.3604e-04, -5.6898e-06, 2.8739e-05, -3.3899e-06),
    13: (-110.47, -4.2016e-02, 1.6246e-02, -8.1477e-03, -3.1703e-03, 3.643e-03, -1.0463e-03, 1.0229e-04),
    14: (0.34487, -2.3702e-03, 3.0429e-02, -2.4868e-02, 1.0338e-02, -1.9969e-03, 1.3207e-04, 1.9673e-06),
    15: (-20.685, -3.3054e-02, 3.1539e-02, -1.7682e-02, 5.7727e-03, -9.1728e-04, 5.9724e-05, -7.2411e-07),
    16: (-8.7809, -2.8046e-02, 8.4517e-03, -5.5249e-03, 1.3334e-03, -1.9882e-04, 1.5867e-05, 1.0226e-07),
    17: (-11.573, -1.0776e-02, 3.1764e-03, -1.4961e-03, 2.8049e-04, -2.1174e-05, 3.955e-07, 1.2275e-08),
    18: (2.7087, -9.755e-02, 2.4538e-02, -3.4657e-03, 3.5161e-04, -2.6147e-05, 1.2118e-06, -2.4773e-08),
    19: (-3.6422, -7.0921e-02, 2.0949e-02, -4.3774e-03, 5.9345e-04, -4.8331e-05, 2.1255e-06, -3.8506e-08),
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
