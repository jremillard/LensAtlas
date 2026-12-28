"""US10996446B2/embodiment-1: miniature camera lens, 6 elements, 3.344 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.344 / 2.2
HALF_FIELD = 41.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.585, 0.209, (1.671, 19.243)),
    (1.186, 0.101, None),
    (1.993, 0.27, (1.702, 41.239)),
    (3.948, 0.115, None),  # 5
    (2.292, 0.416, (1.545, 55.987)),
    (14.102, 0.357, None),
    (-6.983, 0.358, (1.535, 56.093)),
    (-2.223, 0.47, None),
    (-0.729, 0.256, (1.671, 19.243)),  # 10
    (-1.075, 0.03, None),
    (1.916, 1.047, (1.72, 41.978)),
    (1.772, 0.761, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.5811, -1.3233e-01, 1.4603e-01, -1.9325e-01, 1.6846e-02, 1.8122e-01, 1.2108e-01, -2.818e-01),
    3: (-2.3493, -1.3911e-01, 2.3685e-01, -1.6341e-01, -3.6442e-01, 2.4341e-01, 7.8048e-01, -8.4112e-01),
    4: (2.5659, -1.8366e-01, 2.2607e-01, -1.2629e-01, -1.4265e-01, -1.0464e-01, -6.3672e-02, 2.7315e-01),
    5: (-105.03, 4.0404e-02, 1.3694e-02, 1.7016e-01, 6.4834e-02, -4.3759e-01, -4.2912e-01, 8.2968e-01),
    6: (0.43671, -1.4163e-01, 2.3605e-01, -1.6618e-01, -5.3424e-02, 1.7481e-02, 9.4277e-02, -1.5675e-01),
    7: (-52.603, -1.0168e-01, -3.1763e-02, -1.8606e-02, -2.2816e-02, 2.6149e-02, -2.4513e-02, -4.0378e-02),
    8: (2.644, -1.4159e-01, -5.4512e-02, -1.5799e-02, -2.1074e-02, 8.3737e-02, 7.5342e-02, -5.6623e-02),
    9: (2.7413, -6.8638e-02, 8.385e-03, -3.2204e-03, -4.0724e-03, 3.1526e-02, 3.0316e-02, -1.181e-02),
    10: (-3.5923, -6.1779e-02, -1.3632e-02, -7.7234e-03, 9.154e-03, 1.95e-03, -6.5685e-03, -1.8536e-03),
    11: (-2.9632, -8.3783e-03, -1.1743e-02, 6.963e-03, 2.8602e-03, 1.1371e-03, 6.8053e-04, -1.2802e-04),
    12: (-18.927, -1.1023e-01, 1.5656e-02, 1.0438e-03, 7.9441e-05, -1.6211e-05, -1.6527e-05, 2.0684e-06),
    13: (-6.8539, -5.3044e-02, 1.2305e-02, -2.1541e-03, 1.5335e-04, 2.5522e-06, -7.0944e-07, -3.0936e-08),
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
