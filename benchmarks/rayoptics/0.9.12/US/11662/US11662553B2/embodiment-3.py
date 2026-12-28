"""US11662553B2/embodiment-3: miniature camera lens, 5 elements, 3.562 mm, f/2.53. RayOptics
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
EPD = 3.562 / 2.53
HALF_FIELD = 35.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.122, None),  # 1: stop
    (1.514, 1.295, (1.5444, 55.82)),
    (-15.892, 0.037, None),
    (-4.136, 0.219, (1.67, 19.39)),
    (35.536, 0.159, None),  # 5
    (10.938, 0.34, (1.67, 19.39)),
    (3.127, 0.132, None),
    (2.842, 0.463, (1.5661, 37.71)),
    (-3.527, 0.343, None),
    (-10.786, 0.711, (1.5346, 55.69)),  # 10
    (1.446, 0.25, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.212, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-9.4171, 2.2734e-01, 1.8009e+00, -2.5787e+01, 1.7726e+02, -7.3133e+02, 1.8703e+03, -2.8987e+03, 2.4916e+03, -9.1031e+02),
    3: (316.13, -1.6811e-01, 1.3851e+00, -1.0246e+01, 2.8872e+01, -4.5783e+01, 1.5982e+02, -5.5485e+02, 8.4491e+02, -4.507e+02),
    4: (-67.472, -3.4082e-02, -1.1894e+00, 2.3213e+01, -2.2264e+02, 1.1282e+03, -3.2791e+03, 5.5839e+03, -5.2503e+03, 2.1267e+03),
    5: (915.08, -7.8488e-02, 2.318e+00, -1.5423e+01, 6.0607e+01, -1.5156e+02, 2.5082e+02, -2.7104e+02, 1.7386e+02, -4.9889e+01),
    6: (-5.4878, -5.9784e-01, 3.5629e+00, -2.0075e+01, 8.0851e+01, -2.2724e+02, 4.2645e+02, -5.022e+02, 3.3304e+02, -9.4682e+01),
    7: (-78.992, -7.2611e-01, 3.3495e+00, -1.2072e+01, 3.0039e+01, -5.2207e+01, 6.0993e+01, -4.4673e+01, 1.8181e+01, -3.0705e+00),
    8: (-76.795, -5.4898e-01, 2.2779e+00, -5.1345e+00, 7.2269e+00, -6.5264e+00, 3.2311e+00, -2.5158e-01, -5.3304e-01, 1.8286e-01),
    9: (4.2938, -4.6155e-01, 1.606e+00, -2.3591e+00, 2.1603e+00, -1.3085e+00, 5.1531e-01, -1.2557e-01, 1.7064e-02, -9.8229e-04),
    10: (43.57, -8.4666e-01, 1.994e+00, -2.9107e+00, 2.6291e+00, -1.4445e+00, 4.7451e-01, -8.814e-02, 7.9687e-03, -2.1772e-04),
    11: (-14.901, -1.6675e-01, 2.6073e-01, -2.5342e-01, 1.5262e-01, -5.9495e-02, 1.5026e-02, -2.3749e-03, 2.1288e-04, -8.2082e-06),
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
