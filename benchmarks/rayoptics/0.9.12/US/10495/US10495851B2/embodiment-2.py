"""US10495851B2/embodiment-2: miniature camera lens, 6 elements, 4.06 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 4.06 / 2.1
HALF_FIELD = 36.545

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (1.8378, 0.23, (1.6713, 19.24)),
    (1.2586, 0.03, None),
    (1.4635, 0.632, (1.5441, 56.12)),
    (-17.8314, 0.417, None),  # 5
    (14.0623, 0.23, (1.6713, 19.24)),
    (7.2493, 0.653, None),
    (-2.8473, 0.281, (1.816, 46.62)),
    (-2.2252, 0.03, None),
    (7.8321, 0.67, (1.5352, 56.12)),  # 10
    (-7.6922, 0.698, None),
    (-1.8621, 0.23, (1.5352, 56.12)),
    (6.6836, 0.107, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.1863, -3.6731e-02, 2.4295e-02, -2.6499e-02, -1.2675e-01, 2.5681e-01, -1.964e-01, 5.8431e-02),
    3: (-6.1106, 2.6132e-03, 3.0678e-02, -2.3942e-01, 3.9087e-01, -3.4883e-01, 1.7282e-01, -3.5224e-02),
    4: (-7.809, 6.8356e-02, 2.3352e-02, -1.1034e-01, 1.6907e-01, -8.0703e-02, -1.8096e-02, 1.9138e-02),
    5: (182.45, -4.0061e-02, 1.2149e-02, 7.8137e-02, -2.0751e-01, 3.209e-01, -2.4412e-01, 7.1364e-02),
    6: (140.92, -1.7356e-01, -1.8573e-03, 6.7212e-02, -3.0571e-02, -8.3598e-03, 5.0453e-02, -2.6665e-02),
    7: (7.3934, -1.4364e-01, 5.8254e-03, 2.7417e-02, 6.0005e-03, -2.1868e-04, -2.4659e-03, 6.5693e-03),
    8: (2.2959, 7.4735e-02, -5.9093e-02, 9.7833e-03, 3.7851e-03, -3.4775e-03, -3.3049e-03, 2.5722e-03),
    9: (-6.8195, -2.968e-02, 2.0672e-02, -5.0645e-03, -9.5766e-04, -2.2497e-04, 1.052e-05, 8.9992e-06),
    10: (-24.357, -7.3049e-02, 2.645e-02, -2.7207e-03, -7.5249e-04, 9.2502e-05, 4.4419e-05, -1.7057e-05),
    11: (12.02, -3.7682e-02, -1.075e-02, 2.164e-03, 2.2619e-04, -7.7304e-05, 6.7129e-06, 2.2236e-05),
    12: (-3.6307, -6.988e-02, 1.173e-03, 1.0758e-03, -7.7244e-06, 8.5141e-06, 8.6054e-06, 4.8621e-06),
    13: (2.451, -5.0859e-02, 1.0933e-02, -1.5752e-03, 4.6913e-05, 6.4209e-06, 3.3586e-07, -1.034e-07),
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
