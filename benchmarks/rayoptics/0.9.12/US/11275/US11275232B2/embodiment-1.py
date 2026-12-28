"""US11275232B2/embodiment-1: wide-angle lens, 6 elements, 3.16 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.16 / 2.2
HALF_FIELD = 45.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.17, None),  # 1: stop
    (-1.798, 0.253, (1.5445, 55.99)),
    (-1.572, 0.03, None),
    (1.904, 0.561, (1.5445, 55.99)),
    (4.68, 0.183, None),  # 5
    (11.107, 0.293, (1.6613, 20.37)),
    (8.263, 0.269, None),
    (-5.935, 0.373, (1.5352, 56.09)),
    (-1.985, 0.365, None),
    (-0.677, 0.276, (1.6713, 19.24)),  # 10
    (-1.087, 0.041, None),
    (0.969, 0.705, (1.5352, 56.09)),
    (1.068, 0.942, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.2123, -1.0841e-01, 1.9288e-01, -4.3181e-01, 3.1429e-01, 2.1472e+00, -5.6609e+00, 4.0924e+00),
    3: (-7.9637, -2.3523e-01, 4.5987e-01, -6.8955e-01, 2.0317e-01, 1.9787e+00, -3.7679e+00, 2.1253e+00),
    4: (-2.9673, 5.2796e-02, 3.1167e-02, -9.0518e-02, 2.6703e-02, 2.262e-02, -5.4721e-02, -3.1772e-02),
    5: (-60.521, -8.2294e-02, -1.4569e-01, -1.7097e-02, 1.4251e-01, -7.6225e-02, -3.8011e-02, 2.5613e-02),
    6: (114.76, -1.5058e-01, -1.4179e-01, -8.7104e-02, 1.8386e-01, 1.5936e-01, -4.2459e-02, -7.5788e-02),
    7: (-12.699, -5.614e-02, -8.0806e-02, 7.0877e-03, 7.0092e-02, 2.1491e-02, -4.2754e-02, 3.7977e-02),
    8: (28.354, -1.1176e-01, 3.2241e-02, 1.9152e-02, -3.2007e-02, -4.9004e-03, 7.7743e-02, -2.0354e-02),
    9: (1.4373, -9.7731e-02, 6.1278e-02, 2.5122e-02, 1.0954e-02, 1.4487e-02, 5.7813e-03, -3.2164e-03),
    10: (-4.8819, 3.433e-03, -3.9096e-03, 6.1054e-03, -3.0614e-03, -4.2898e-03, -1.0187e-03, 6.5413e-04),
    11: (-5.8396, 5.4696e-02, -1.286e-02, -1.394e-03, 1.184e-05, 1.6618e-04, 3.0111e-05, -6.8172e-06),
    12: (-5.7502, -6.9612e-02, 8.4969e-03, 2.8394e-04, -1.8293e-05, -4.494e-06, -2.1943e-06, 2.7599e-07),
    13: (-4.3834, -4.6612e-02, 8.5862e-03, -1.2177e-03, 5.8984e-05, 2.8734e-06, -4.9541e-08, -2.7393e-08),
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
