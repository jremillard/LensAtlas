"""US11275232B2/embodiment-3: wide-angle lens, 6 elements, 3.176 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.176 / 2.2
HALF_FIELD = 45.625

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.16, None),  # 1: stop
    (-2.931, 0.281, (1.5445, 55.99)),
    (-1.793, 0.03, None),
    (2.3, 0.543, (1.5445, 55.99)),
    (4.819, 0.177, None),  # 5
    (11.291, 0.259, (1.6613, 20.37)),
    (6.777, 0.24, None),
    (-5.746, 0.389, (1.5352, 56.09)),
    (-1.947, 0.234, None),
    (-0.698, 0.321, (1.6713, 19.24)),  # 10
    (-1.144, 0.03, None),
    (0.983, 0.734, (1.5352, 56.09)),
    (1.082, 1.05, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.8156, -1.8013e-01, 2.0451e-01, -3.8179e-01, 3.3184e-01, 2.0717e+00, -5.7654e+00, 4.2243e+00),
    3: (-8.4586, -2.6582e-01, 4.3217e-01, -6.6366e-01, 2.177e-01, 2.0172e+00, -4.0588e+00, 2.4093e+00),
    4: (-0.93059, 6.5931e-02, 2.6581e-02, -8.3786e-02, 2.5638e-02, -1.2638e-03, -5.8886e-02, 1.8083e-02),
    5: (-33.565, -7.391e-02, -1.5611e-01, -2.6651e-02, 1.6062e-01, -6.6646e-02, -5.8475e-02, 4.262e-02),
    6: (121.41, -1.4318e-01, -1.3965e-01, -8.505e-02, 1.9022e-01, 1.6536e-01, -5.704e-02, -7.5053e-02),
    7: (8.1558, -5.5815e-02, -7.3586e-02, 1.9096e-02, 7.2894e-02, 1.7785e-02, -4.7089e-02, 3.4322e-02),
    8: (27.54, -1.0946e-01, 3.3244e-02, 1.474e-02, -2.8588e-02, -1.1085e-02, 8.2785e-02, -2.3556e-02),
    9: (1.4545, -9.6551e-02, 6.2247e-02, 2.5727e-02, 1.2229e-02, 1.4073e-02, 5.4331e-03, -2.4172e-03),
    10: (-4.8812, 8.9499e-03, -4.5397e-03, 6.5157e-03, -2.911e-03, -5.277e-03, -2.01e-03, 1.9946e-04),
    11: (-5.6784, 5.4916e-02, -1.3242e-02, -1.7517e-03, -1.13e-04, 1.2921e-04, 3.0614e-05, 1.1389e-05),
    12: (-5.3, -6.928e-02, 8.572e-03, 2.9088e-04, -2.0325e-05, -5.1221e-06, -2.1923e-06, 2.8563e-07),
    13: (-4.0983, -4.6942e-02, 8.5338e-03, -1.1886e-03, 6.0135e-05, 2.7149e-06, -8.1913e-08, -2.6581e-08),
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
