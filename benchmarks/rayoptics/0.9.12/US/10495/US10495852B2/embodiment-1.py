"""US10495852B2/embodiment-1: miniature camera lens, 6 elements, 4.091 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.091 / 2.2
HALF_FIELD = 43.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.17, None),  # 1: stop
    (1.996, 0.433, (1.5449, 55.93)),
    (7.197, 0.04, None),
    (4.761, 0.215, (1.6613, 20.37)),
    (3.649, 0.48, None),  # 5
    (-4.28, 0.21, (1.6713, 19.24)),
    (-17.5, 0.087, None),
    (4.592, 0.345, (1.7292, 54.68)),
    (20.948, 0.794, None),
    (26.743, 0.582, (1.713, 53.87)),  # 10
    (-2.834, 0.92, None),
    (-1.872, 0.25, (1.5352, 56.09)),
    (6.742, 0.135, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0049929, -1.511e-03, -1.7561e-02, -3.9231e-04, -6.8706e-03, -1.9439e-02, 1.0972e-02, -1.6037e-04),
    3: (-0.35476, -8.0153e-02, 2.3611e-02, 1.1124e-02, -1.4584e-02, -3.6157e-03, -2.3148e-03, 3.1318e-03),
    4: (-35.276, -2.7299e-02, 3.3697e-02, 3.4425e-02, 1.2846e-02, -6.8175e-03, -5.9568e-03, 2.5933e-03),
    5: (0.0, -1.0411e-02, 1.4751e-02, 2.7245e-02, -4.6675e-03, -1.23e-04, 7.9344e-03, 7.1843e-04),
    6: (10.984, -3.6169e-02, -3.8471e-02, 6.9837e-03, 1.1219e-02, -1.4129e-02, -4.9368e-03, 1.7388e-02),
    7: (196.16, -7.6096e-02, 1.6295e-02, 9.3365e-03, -1.2522e-02, 7.3048e-03, -1.8528e-03, 1.4254e-03),
    8: (0.0, -9.2549e-02, 4.4172e-02, -4.7038e-03, -1.0124e-03, 4.2197e-04, 1.3173e-04, -1.0429e-04),
    9: (0.0, -5.4314e-02, 8.2947e-03, 8.0913e-04, 3.0962e-03, -4.7016e-04, 7.6031e-05, -8.2622e-05),
    10: (0.0, -1.1751e-02, 5.4826e-03, -3.0643e-03, 3.7403e-04, 1.2195e-05, 1.5002e-06, -7.2204e-07),
    11: (-0.22208, 1.7465e-02, 5.0067e-03, -1.8474e-03, 2.6092e-04, -6.1568e-06, -8.4014e-07, -3.3499e-08),
    12: (-3.4503, -4.2101e-02, 7.7246e-03, 1.0535e-04, -6.3644e-05, -5.4689e-06, 1.3076e-06, -5.688e-08),
    13: (3.3862, -3.1532e-02, 3.2915e-03, -1.9848e-04, 6.9586e-06, -5.0163e-06, 7.9991e-07, -3.9511e-08),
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
