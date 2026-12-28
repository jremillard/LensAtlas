"""US10613299B2/embodiment-2: miniature camera lens, 6 elements, 3.803 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.803 / 2.1
HALF_FIELD = 38.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (2.381, 0.24, (1.8052, 25.46)),
    (1.662, 0.047, None),
    (1.595, 0.632, (1.5445, 55.99)),
    (-7.638, 0.63, None),  # 5
    (-189.407, 0.302, (1.651, 21.51)),
    (5.11, 0.31, None),
    (-2.364, 0.421, (1.5352, 56.09)),
    (-1.567, 0.035, None),
    (19.583, 0.577, (1.8014, 45.45)),  # 10
    (-3.954, 0.633, None),
    (-1.752, 0.24, (1.5352, 56.09)),
    (4.368, 0.195, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-10.508, -9.8842e-04, -4.5706e-02, -4.0848e-02, 6.5219e-02, 2.9731e-02, -1.1212e-01, 5.9954e-02),
    3: (-5.2492, -9.7688e-03, -3.36e-02, -6.28e-02, 9.6851e-02, -3.9538e-02, -1.9448e-02, 1.8804e-02),
    4: (-3.8591, 6.1725e-02, 7.4145e-03, -3.7191e-02, 4.6431e-02, -8.7247e-03, -1.2856e-02, 5.2166e-03),
    5: (0.0, -2.8196e-02, 1.2492e-02, 3.3996e-02, -3.4963e-02, 2.4279e-02, -2.1035e-02, 6.4565e-03),
    6: (0.0, -2.3051e-01, 2.9344e-02, 5.0414e-02, -7.8596e-02, 6.2519e-03, 6.7083e-02, -4.1016e-02),
    7: (0.0, -1.8545e-01, 5.666e-02, -1.7043e-02, 1.0955e-03, 4.5177e-03, 1.1194e-03, 4.2315e-04),
    8: (2.029, 5.3824e-02, -3.3667e-02, 1.0399e-02, 1.2569e-03, -1.2752e-04, 1.0571e-03, 1.4045e-03),
    9: (-3.0784, -5.0236e-02, 1.2178e-02, 5.672e-03, -1.9087e-03, -1.3241e-04, 2.854e-04, 2.161e-05),
    10: (0.0, -1.2917e-02, 8.26e-03, -1.1535e-03, -4.9243e-04, 3.4718e-05, 3.1165e-05, -8.2163e-06),
    11: (0.0, 7.9107e-03, 3.8585e-03, 4.7134e-04, -1.7946e-04, -5.7894e-05, -3.4626e-06, 2.4522e-06),
    12: (-4.4735, -4.1329e-02, 3.8142e-03, 7.2258e-04, -1.5972e-05, 3.139e-06, -7.4828e-07, -2.561e-08),
    13: (-0.87071, -3.8195e-02, 3.9255e-03, -9.1729e-05, -3.0446e-05, -2.0278e-06, 2.7469e-07, 1.2907e-08),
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
