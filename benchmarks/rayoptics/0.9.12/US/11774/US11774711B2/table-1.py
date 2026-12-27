"""US11774711B2/table-1: wide-angle lens, 5 elements, 2.637 mm, f/2.28. RayOptics 0.9.12.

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
EPD = 2.637 / 2.28
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.028, None),  # 1: stop
    (3.319, 0.523, (1.5444, 55.82)),
    (-7.082, 0.343, None),
    (3.466, 0.241, (1.67, 19.39)),
    (3.405, 0.208, None),  # 5
    (-1.862, 0.719, (1.5346, 55.69)),
    (-0.905, 0.03, None),
    (1.496, 0.31, (1.67, 19.39)),
    (0.932, 0.276, None),
    (1.11, 0.32, (1.5346, 55.69)),  # 10
    (0.827, 0.376, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.436, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (17.69, -2.3981e-01, 2.427e+00, -4.3756e+01, 4.4073e+02, -2.7584e+03, 1.0785e+04, -2.5592e+04, 3.3659e+04, -1.8799e+04),
    3: (-71.702, -2.9901e-01, 1.4373e+00, -2.0542e+01, 1.8033e+02, -1.005e+03, 3.5501e+03, -7.6542e+03, 9.1513e+03, -4.6337e+03),
    4: (11.536, -3.83e-01, 5.7224e-01, -6.1942e+00, 3.0818e+01, -9.4419e+01, 1.8178e+02, -2.082e+02, 1.2885e+02, -3.3124e+01),
    5: (7.5668, -2.2579e-01, 4.7847e-01, -3.4768e+00, 1.2451e+01, -2.7452e+01, 3.905e+01, -3.3944e+01, 1.6165e+01, -3.2152e+00),
    6: (-0.76818, 5.1665e-02, 3.1741e-01, -1.4649e+00, 4.7991e+00, -1.1615e+01, 1.937e+01, -1.9452e+01, 1.0411e+01, -2.283e+00),
    7: (-0.69155, -1.1922e-01, 1.6228e+00, -7.0139e+00, 1.8616e+01, -3.1712e+01, 3.4589e+01, -2.3197e+01, 8.7127e+00, -1.4022e+00),
    8: (-22.893, 2.2731e-01, -1.0537e+00, 2.1766e+00, -2.8846e+00, 2.4306e+00, -1.2861e+00, 4.1125e-01, -7.2252e-02, 5.3359e-03),
    9: (-3.0541, -3.1517e-01, 3.7854e-01, -3.3657e-01, 1.6002e-01, -2.5472e-02, -9.3159e-03, 5.063e-03, -8.7525e-04, 5.4021e-05),
    10: (-1.3085, -6.6312e-01, 7.6422e-01, -7.8228e-01, 5.6117e-01, -2.5638e-01, 7.2852e-02, -1.2453e-02, 1.1718e-03, -4.6658e-05),
    11: (-3.9576, -2.6624e-01, 3.002e-01, -2.9111e-01, 1.9027e-01, -7.8242e-02, 1.9959e-02, -3.0663e-03, 2.5979e-04, -9.3187e-06),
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
