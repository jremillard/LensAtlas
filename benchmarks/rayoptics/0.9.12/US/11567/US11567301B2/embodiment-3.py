"""US11567301B2/embodiment-3: miniature camera lens, 7 elements, 5.216 mm, f/1.58. RayOptics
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
EPD = 5.216 / 1.58
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.708, None),  # 1: stop
    (2.13, 0.997, (1.5357, 74.64)),
    (6.532, 0.132, None),
    (5.539, 0.23, (1.6153, 25.94)),
    (4.263, 0.396, None),  # 5
    (68.231, 0.23, (1.67, 19.39)),
    (9.306, 0.082, None),
    (9.154, 0.582, (1.5444, 55.82)),
    (-38.26, 0.475, None),
    (6.914, 0.357, (1.5661, 37.71)),  # 10
    (4.647, 0.241, None),
    (4.302, 0.616, (1.5444, 55.82)),
    (-3.232, 0.415, None),
    (-6.429, 0.32, (1.5346, 55.69)),
    (1.842, 0.264, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.655, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.38111, 4.498e-03, 1.9764e-03, -8.236e-04, 7.848e-04, -4.2257e-04, 1.4906e-04, -2.7774e-05),
    3: (2.2558, -3.5027e-02, 2.0526e-02, -1.2714e-02, 8.4478e-03, -4.5774e-03, 1.3794e-03, -1.6617e-04),
    4: (-26.281, -4.3483e-02, 2.0403e-02, 2.3798e-02, -3.421e-02, 2.044e-02, -6.2097e-03, 8.4183e-04),
    5: (7.8556, -4.8126e-02, 1.541e-02, 2.5219e-02, -3.8555e-02, 2.3224e-02, -7.2259e-03, 8.8428e-04),
    6: (98.77, -6.3745e-02, 6.3073e-02, -1.0598e-01, 1.1035e-01, -7.1636e-02, 2.4554e-02, -3.2761e-03),
    7: (-64.616, -1.0959e-01, 1.6224e-01, -2.3267e-01, 2.1773e-01, -1.2319e-01, 3.742e-02, -4.4574e-03),
    8: (-31.876, -1.054e-01, 1.3017e-01, -1.6672e-01, 1.4087e-01, -7.1687e-02, 1.9213e-02, -1.9936e-03),
    9: (0.0, -6.177e-02, 4.5737e-02, -5.1757e-02, 3.425e-02, -1.315e-02, 2.5592e-03, -1.9317e-04),
    10: (-35.255, -1.3132e-01, 1.1029e-01, -8.0872e-02, 3.3879e-02, -8.1066e-03, 9.5293e-04, -3.8613e-05),
    11: (-11.58, -1.7259e-01, 9.497e-02, -4.5862e-02, 1.3655e-02, -2.0804e-03, 1.3981e-04, -2.5305e-06),
    12: (-3.0199, -1.3047e-02, -2.5079e-02, 1.0253e-02, -3.2603e-03, 6.4263e-04, -6.2027e-05, 2.2705e-06),
    13: (-18.276, 7.6991e-02, -6.0992e-02, 1.9678e-02, -4.2763e-03, 6.313e-04, -5.3011e-05, 1.8275e-06),
    14: (0.015022, -1.3554e-01, 4.5571e-02, -6.9735e-03, 6.0596e-04, -3.0722e-05, 8.5122e-07, -1.0034e-08),
    15: (-10.837, -8.4092e-02, 2.9394e-02, -5.8713e-03, 7.0357e-04, -5.198e-05, 2.1759e-06, -3.8803e-08),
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
