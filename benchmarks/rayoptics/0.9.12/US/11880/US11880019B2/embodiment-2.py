"""US11880019B2/embodiment-2: miniature camera lens, 8 elements, 5.241 mm, f/2. RayOptics 0.9.12.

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
EPD = 5.241 / 2
HALF_FIELD = 25.195

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.503, None),  # 1: stop
    (1.748, 0.633, (1.5444, 55.82)),
    (11.095, 0.05, None),
    (4.992, 0.203, (1.5444, 55.82)),
    (10.795, 0.052, None),  # 5
    (22.0, 0.229, (1.6701, 19.39)),
    (3.682, 0.172, None),
    (-96.452, 0.281, (1.5444, 55.82)),
    (19.892, 0.249, None),
    (5.376, 0.362, (1.64, 23.54)),  # 10
    (6.611, 0.342, None),
    (-10.157, 0.268, (1.6701, 19.39)),
    (-8.533, 0.32, None),
    (-13.827, 0.25, (1.5444, 55.82)),
    (-5.384, 0.762, None),  # 15
    (-2.925, 0.425, (1.5346, 55.69)),
    (11.951, 0.276, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.384, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.99489, 1.7352e-02, -9.4856e-03, 6.5863e-02, -1.7258e-01, 2.6871e-01, -2.59e-01, 1.4977e-01, -4.7547e-02, 6.309e-03),
    3: (20.371, 7.1216e-03, -1.7406e-03, -1.9638e-03, -9.5162e-04, -5.2365e-04, -1.8749e-04, 2.6775e-04, 2.5849e-06, 5.0593e-06),
    4: (0.20966, 1.9847e-03, -5.0488e-03, -5.2287e-03, -2.0788e-03, 4.0248e-04, 1.0589e-03, 4.9303e-04, 1.3174e-05, 1.9052e-05),
    5: (-144.9, -5.0657e-02, 1.9055e-01, -4.0959e-01, 6.3056e-01, -7.2462e-01, 6.2357e-01, -3.5676e-01, 1.1558e-01, -1.5728e-02),
    6: (-344.62, -5.8758e-02, 2.9181e-01, -6.0928e-01, 9.384e-01, -1.0605e+00, 9.0374e-01, -5.2811e-01, 1.7867e-01, -2.6011e-02),
    7: (2.8378, -3.8475e-02, 2.1122e-01, -4.694e-01, 1.0123e+00, -1.7144e+00, 2.2799e+00, -1.956e+00, 9.0416e-01, -1.7178e-01),
    8: (-1000.0, 1.7912e-02, 1.7315e-01, -3.6536e-01, 9.1257e-01, -1.4425e+00, 1.601e+00, -1.1503e+00, 4.503e-01, -6.95e-02),
    9: (245.35, 1.3197e-03, 1.1981e-01, -2.0949e-02, -3.0375e-01, 1.3776e+00, -2.9736e+00, 3.5593e+00, -2.233e+00, 5.7355e-01),
    10: (-29.217, -1.1894e-01, 9.2162e-02, -3.6792e-01, 1.3521e+00, -3.2215e+00, 4.9182e+00, -4.5934e+00, 2.3752e+00, -5.2342e-01),
    11: (-41.418, -1.2783e-01, 4.5781e-02, -3.2654e-01, 1.1069e+00, -2.2357e+00, 2.7726e+00, -2.0687e+00, 8.4787e-01, -1.4729e-01),
    12: (-42.96, -8.5502e-02, -2.2358e-01, 8.182e-01, -2.3369e+00, 4.2599e+00, -4.8869e+00, 3.3837e+00, -1.2891e+00, 2.0819e-01),
    13: (-0.11321, -7.0453e-02, -1.0269e-01, 2.7784e-01, -4.6365e-01, 5.4676e-01, -4.3434e-01, 2.1263e-01, -5.5776e-02, 5.8828e-03),
    14: (-880.11, -1.1694e-01, -5.9162e-02, 3.1858e-02, 8.8004e-02, -1.9188e-01, 1.9278e-01, -1.1056e-01, 3.3355e-02, -3.9704e-03),
    15: (6.1402, -1.4707e-02, -1.2031e-01, 1.4673e-01, -1.2065e-01, 7.5661e-02, -3.21e-02, 8.0571e-03, -1.0202e-03, 5.1018e-05),
    16: (-2.5715, -7.7336e-02, 2.5483e-02, -3.2592e-03, 4.7408e-04, -9.774e-05, 3.2304e-05, -4.4041e-06, 7.6942e-08, -1.3297e-08),
    17: (-437.63, -6.4549e-02, 1.7428e-02, -4.09e-03, 7.4687e-04, -1.429e-04, 2.5757e-05, -2.8976e-06, 1.9661e-07, -3.1587e-09),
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
