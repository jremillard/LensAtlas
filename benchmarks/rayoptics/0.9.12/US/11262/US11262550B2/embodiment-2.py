"""US11262550B2/embodiment-2: miniature camera lens, 6 elements, 3.623 mm, f/1.79. RayOptics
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
EPD = 3.623 / 1.79
HALF_FIELD = 38.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.246, None),  # 1: stop
    (1.996, 0.631, (1.5444, 55.82)),
    (2.382, 0.207, None),
    (4.852, 0.237, (1.67, 19.39)),
    (2.063, 0.033, None),  # 5
    (2.45, 0.705, (1.5444, 55.82)),
    (-8.18, 0.072, None),
    (1.655, 0.265, (1.615, 25.92)),
    (2.282, 0.61, None),
    (6.8, 0.62, (1.5444, 55.82)),  # 10
    (11.559, 0.567, None),
    (2.165, 0.459, (1.5346, 55.69)),
    (1.231, 0.566, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.003, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.8996, 5.5279e-03, 4.8279e-03, -2.7208e-02, 5.2255e-02, -6.3332e-02, 4.4937e-02, -1.7131e-02, 2.8842e-03, -1.1787e-04),
    3: (2.4084, -4.1524e-02, 5.627e-02, -2.2423e-01, 3.4788e-01, -2.9331e-01, 3.534e-02, 1.3059e-01, -9.7311e-02, 2.3202e-02),
    4: (0.64071, -1.6457e-01, 2.544e-01, -5.3262e-01, 6.2206e-01, -2.9245e-01, -1.6769e-01, 2.776e-01, -1.2238e-01, 1.8292e-02),
    5: (-0.42221, -3.3924e-01, 7.4548e-01, -1.4808e+00, 2.0621e+00, -2.3458e+00, 2.3138e+00, -1.6652e+00, 6.9869e-01, -1.2402e-01),
    6: (3.2953, -2.7905e-01, 6.5809e-01, -1.559e+00, 2.868e+00, -4.525e+00, 5.3289e+00, -4.0386e+00, 1.7146e+00, -3.107e-01),
    7: (40.301, -3.1387e-01, 5.0688e-01, -3.2672e-01, -6.5296e-01, 1.9511e+00, -2.3912e+00, 1.6198e+00, -5.8923e-01, 8.9949e-02),
    8: (-0.50033, -2.2231e-01, 3.1097e-01, -3.2732e-01, 2.6123e-01, -1.7291e-01, 8.7692e-02, -2.9511e-02, 5.5819e-03, -4.3972e-04),
    9: (-0.46219, 6.4664e-02, -2.7151e-01, 5.0885e-01, -5.5141e-01, 3.6476e-01, -1.5004e-01, 3.7287e-02, -5.1121e-03, 2.945e-04),
    10: (-6.0035, 2.0788e-02, -1.6576e-02, -4.5199e-02, 5.3385e-02, -3.0056e-02, 9.1941e-03, -1.5386e-03, 1.326e-04, -4.6133e-06),
    11: (30.183, 4.4266e-02, -2.5504e-03, -3.1616e-02, 2.4204e-02, -9.2812e-03, 2.0732e-03, -2.6854e-04, 1.823e-05, -4.7762e-07),
    12: (-0.42196, -2.0649e-01, 8.4395e-02, -2.1273e-02, 1.0164e-03, 1.1792e-03, -3.8495e-04, 5.3488e-05, -3.546e-06, 9.128e-08),
    13: (-0.97738, -2.3069e-01, 1.0754e-01, -3.7891e-02, 9.3478e-03, -1.5624e-03, 1.7053e-04, -1.1512e-05, 4.3113e-07, -6.7895e-09),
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
