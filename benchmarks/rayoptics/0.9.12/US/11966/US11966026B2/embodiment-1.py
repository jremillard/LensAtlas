"""US11966026B2/embodiment-1: miniature camera lens, 9 elements, 7.65 mm, f/2. RayOptics 0.9.12.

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
EPD = 7.65 / 2
HALF_FIELD = 38.645

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, None),  # 1: stop
    (-119.237, 0.2, (1.6479, 21.96)),
    (5.782, 0.03, None),
    (3.488, 0.214, (1.6449, 22.54)),
    (4.852, 0.03, None),  # 5
    (5.019, 0.86, (1.5444, 55.82)),
    (-24.887, 0.391, None),
    (6.712, 0.445, (1.6359, 23.82)),
    (11.817, 1.68, None),
    (37.391, 0.25, (1.6153, 25.94)),  # 10
    (21.897, 0.274, None),
    (567.066, 1.22, (1.5346, 55.69)),
    (-20.099, 0.03, None),
    (34.429, 0.29, (1.661, 20.53)),
    (6.743, 0.224, None),  # 15
    (2.394, 1.114, (1.5661, 37.71)),
    (3.856, 2.177, None),
    (-13.477, 0.553, (1.6701, 19.39)),
    (7.876, 0.2, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.148, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (90.0, -4.8568e-03, 7.4461e-03, -9.7992e-03, 7.4667e-03, -3.5622e-03, 1.1014e-03, -2.1725e-04, 2.5046e-05, -1.2886e-06),
    3: (6.381, -5.0241e-02, 6.2986e-02, -6.4937e-02, 4.3316e-02, -1.9091e-02, 5.5531e-03, -1.0391e-03, 1.1451e-04, -5.7029e-06),
    4: (1.6162, -4.6608e-02, 4.1172e-02, -3.5828e-02, 1.9899e-02, -7.5292e-03, 1.9878e-03, -3.7624e-04, 4.7114e-05, -2.8497e-06),
    5: (-5.2124, 2.4929e-02, -4.8733e-02, 5.6252e-02, -4.0271e-02, 1.8351e-02, -5.3611e-03, 9.6822e-04, -9.7794e-05, 4.1967e-06),
    6: (3.7515, 1.7738e-02, -3.9638e-02, 4.065e-02, -2.5334e-02, 9.8433e-03, -2.4213e-03, 3.676e-04, -3.1484e-05, 1.1481e-06),
    7: (1.2515, -6.2292e-04, 8.0293e-04, -8.7007e-04, 7.3724e-04, -3.7908e-04, 1.037e-04, -1.3277e-05, 4.2469e-07, 2.5111e-08),
    8: (-18.421, 2.4729e-03, -1.142e-03, 2.6537e-05, 5.572e-05, -1.8527e-05, -6.2377e-06, 5.3996e-06, -1.102e-06, 7.3617e-08),
    9: (5.3973, -5.7334e-03, -3.2366e-04, 5.6818e-05, -8.9277e-05, 6.845e-05, -3.2298e-05, 9.2994e-06, -1.3372e-06, 7.5282e-08),
    10: (123.86, 2.1733e-03, -7.6968e-03, 1.4275e-03, 1.4762e-04, -1.4931e-04, 3.6509e-05, -4.4982e-06, 3.0207e-07, -9.917e-09),
    11: (58.08, 1.208e-02, -9.3644e-03, 1.5962e-03, 1.7105e-04, -1.3917e-04, 3.0288e-05, -3.3459e-06, 1.8917e-07, -4.3972e-09),
    12: (-3997.7, 2.9291e-03, 3.0085e-04, -9.98e-04, 3.7187e-04, -6.7493e-05, 6.1999e-06, -1.9292e-07, -9.9598e-09, 6.7953e-10),
    13: (45.209, -3.9723e-02, 1.9969e-02, -8.0237e-03, 2.2401e-03, -4.4128e-04, 6.0337e-05, -5.4458e-06, 2.9065e-07, -6.9445e-09),
    14: (-90.0, -4.9852e-03, 4.1478e-03, -1.7905e-03, 5.0876e-04, -9.9985e-05, 1.308e-05, -1.09e-06, 5.2344e-08, -1.1093e-09),
    15: (-88.248, 3.2271e-03, -2.9263e-03, 1.223e-03, -2.7061e-04, 3.5549e-05, -2.9195e-06, 1.4718e-07, -4.141e-09, 4.9488e-11),
    16: (-8.1758, 3.1883e-03, -3.7978e-03, 8.6253e-04, -1.7427e-04, 2.7595e-05, -3.1118e-06, 2.286e-07, -9.4247e-09, 1.6212e-10),
    17: (-4.1891, 4.9143e-03, -1.9143e-03, 2.505e-04, -2.0238e-05, 1.1094e-06, -4.1477e-08, 1.0116e-09, -1.4456e-11, 9.1244e-14),
    18: (2.0295, -1.6013e-02, 3.1688e-03, -3.0752e-04, 1.9333e-05, -8.4003e-07, 2.5265e-08, -5.0208e-10, 5.9105e-12, -3.1112e-14),
    19: (-25.143, -8.5674e-03, 1.2369e-03, -1.0065e-04, 4.9318e-06, -1.4785e-07, 2.569e-09, -2.3662e-11, 1.3122e-13, -8.7234e-16),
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
