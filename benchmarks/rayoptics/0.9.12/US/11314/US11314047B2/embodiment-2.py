"""US11314047B2/embodiment-2: miniature camera lens, 6 elements, 5.396 mm, f/1.75. RayOptics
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
EPD = 5.396 / 1.75
HALF_FIELD = 36.19

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.498, None),  # 1: stop
    (2.594, 0.687, (1.5444, 55.82)),
    (8.021, 0.563, None),
    (15.239, 0.286, (1.6701, 19.39)),
    (12.588, 0.282, None),  # 5
    (51.246, 0.489, (1.5444, 55.82)),
    (-10.121, 0.415, None),
    (-3.35, 0.701, (1.6449, 22.54)),
    (-15.708, 0.183, None),
    (7.823, 1.3, (1.5444, 55.82)),  # 10
    (-2.11, 0.64, None),
    (-11.243, 0.649, (1.5444, 55.82)),
    (2.102, 0.647, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.324, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.23079, -3.8276e-06, 9.5408e-06, 3.9192e-06, 1.1413e-06, 1.4602e-08, -1.2222e-07, -9.273e-08, -5.1195e-08, -2.476e-08),
    3: (1.0341, 4.6943e-05, 3.6512e-06, -3.1145e-06, -2.4333e-06, -1.2726e-06, -5.7584e-07, -2.3842e-07, -9.1122e-08, -3.1511e-08),
    4: (98.974, -1.3353e-02, 4.4244e-03, -6.1848e-04, -2.762e-04, 2.543e-04, -1.1432e-04, 3.1725e-05, -5.9019e-06, -3.3806e-07),
    5: (72.347, -1.5178e-02, 4.9301e-03, 1.7365e-03, -4.7415e-03, 4.292e-03, -2.4033e-03, 8.2127e-04, -1.563e-04, 1.1453e-05),
    6: (500.01, -2.6276e-02, -2.8362e-03, 1.6264e-02, -6.3736e-02, 1.0498e-01, -9.9709e-02, 5.535e-02, -1.6739e-02, 2.1317e-03),
    7: (-178.34, -4.6845e-02, 9.1908e-04, 2.7718e-02, -7.694e-02, 9.4138e-02, -6.7755e-02, 2.9316e-02, -7.0345e-03, 7.1755e-04),
    8: (-16.237, -7.2457e-02, 2.3369e-02, -1.7512e-02, 1.7296e-02, -1.6034e-02, 9.4851e-03, -3.053e-03, 4.9199e-04, -3.1406e-05),
    9: (-13.381, -2.7839e-02, 3.5742e-03, -7.981e-04, 5.2813e-04, -3.2984e-04, 1.1978e-04, -2.226e-05, 1.993e-06, -6.765e-08),
    10: (-200.04, 1.5874e-02, -1.6078e-02, 5.0852e-03, 2.2599e-04, -8.2355e-04, 3.1556e-04, -6.0157e-05, 5.8628e-06, -2.2854e-07),
    11: (-2.0275, 2.4346e-02, -8.5741e-03, 8.559e-04, 6.5029e-04, -2.5687e-04, 4.035e-05, -3.213e-06, 1.2677e-07, -1.912e-09),
    12: (6.0122, -2.2509e-02, 7.3648e-04, 1.03e-03, -2.0899e-04, 2.0139e-05, -1.1334e-06, 3.8081e-08, -7.1271e-10, 5.6579e-12),
    13: (-6.1204, -1.889e-02, 3.8996e-03, -5.9356e-04, 6.2917e-05, -4.4417e-06, 1.9226e-07, -4.5618e-09, 4.5721e-11, -6.1531e-14),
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
