"""US11215794B2/embodiment-3: miniature camera lens, 6 elements, 3.259 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.259 / 2.2
HALF_FIELD = 44.76

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.135, None),  # 1: stop
    (1.738, 0.31, (1.5445, 55.99)),
    (1.863, 0.083, None),
    (1.762, 0.39, (1.5445, 55.99)),
    (2.551, 0.189, None),  # 5
    (4.412, 0.232, (1.6613, 20.37)),
    (5.858, 0.178, None),
    (3.93, 0.442, (1.5352, 56.09)),
    (-4.973, 0.267, None),
    (-0.806, 0.327, (1.6713, 19.24)),  # 10
    (-1.368, 0.026, None),
    (1.094, 0.856, (1.5352, 56.09)),
    (1.161, 0.873, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.88574, -1.0262e-01, 3.2621e-02, 4.3098e-01, 6.8361e-01, -8.879e+00, 1.8841e+01, -1.2197e+01),
    3: (-24.32, -6.5967e-02, -2.1582e-03, -2.7525e-01, 1.1937e+00, 1.9263e+00, -8.9198e+00, 8.9323e+00),
    4: (-18.43, -1.2753e-01, -2.4217e-01, 1.2269e-01, 9.1138e-01, -1.2654e-01, -3.4014e+00, 3.997e+00),
    5: (0.0, -1.5639e-01, -1.7313e-01, -2.8213e-02, 3.6661e-01, -3.0204e-01, -9.5018e-01, 8.6077e-01),
    6: (11.211, -6.6546e-02, -4.7265e-02, -4.7374e-02, 1.8178e-02, -7.7996e-02, -1.9913e-01, 1.2701e-01),
    7: (-13.612, -7.7068e-02, -1.8836e-02, 3.8633e-02, 2.8069e-03, -9.8106e-02, -2.1237e-02, 8.5996e-02),
    8: (1.2765, -1.2e-01, 2.9373e-02, 5.8073e-03, -4.2202e-02, -1.5493e-02, 8.2964e-02, -5.108e-02),
    9: (-5.153, -1.155e-01, 4.8814e-02, 1.5989e-02, -8.5999e-04, 2.6877e-03, -2.2092e-04, -4.6483e-03),
    10: (-6.5335, -2.743e-02, -7.6684e-03, 1.0014e-02, 4.3486e-03, -2.1129e-03, -1.2461e-03, -2.3639e-04),
    11: (-11.336, 5.0593e-02, -1.6237e-02, -9.9433e-04, 4.19e-04, 2.2843e-04, 7.2295e-05, -2.7679e-05),
    12: (-5.3209, -7.6139e-02, 1.075e-02, 1.628e-04, -3.8824e-05, -4.8753e-06, -2.0846e-06, 3.1207e-07),
    13: (-4.5874, -4.1927e-02, 7.3721e-03, -9.747e-04, 4.7035e-05, -9.8375e-07, -4.7147e-08, 1.6943e-08),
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
