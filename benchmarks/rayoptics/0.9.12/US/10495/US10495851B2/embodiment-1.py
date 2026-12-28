"""US10495851B2/embodiment-1: miniature camera lens, 6 elements, 3.973 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.973 / 2.1
HALF_FIELD = 36.91

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (1.9444, 0.23, (1.6713, 19.24)),
    (1.4906, 0.03, None),
    (1.6595, 0.594, (1.5441, 56.12)),
    (-16.0256, 0.577, None),  # 5
    (-5.1965, 0.327, (1.6713, 19.24)),
    (-24.9676, 0.452, None),
    (-2.6613, 0.291, (1.713, 53.87)),
    (-2.1236, 0.03, None),
    (3.7467, 0.644, (1.5352, 56.12)),  # 10
    (-8.7924, 0.671, None),
    (-1.9472, 0.231, (1.5352, 56.12)),
    (5.09, 0.134, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.2955, -4.5681e-02, 6.557e-03, -2.0478e-02, -1.2598e-01, 2.5238e-01, -2.0181e-01, 6.4079e-02),
    3: (-5.1963, -1.4963e-02, 2.4625e-02, -2.4185e-01, 3.7989e-01, -3.5131e-01, 1.8508e-01, -3.8022e-02),
    4: (-7.2991, 8.0153e-02, 1.0647e-02, -1.1517e-01, 1.7632e-01, -7.3715e-02, -1.7938e-02, 1.4958e-02),
    5: (103.06, -3.7481e-02, 1.0864e-02, 8.0553e-02, -2.022e-01, 3.2238e-01, -2.4749e-01, 6.7578e-02),
    6: (-5.8464, -1.8103e-01, -6.4047e-03, 8.2479e-02, -2.8615e-02, -1.1267e-02, 4.5837e-02, -3.6105e-02),
    7: (-102.19, -1.4203e-01, 1.6931e-02, 2.2039e-02, 6.6084e-03, 3.3351e-03, -4.1001e-03, 3.2995e-04),
    8: (2.3537, 9.3548e-02, -6.0035e-02, 1.2488e-02, 7.3975e-03, -1.874e-03, -3.2015e-03, 1.8851e-03),
    9: (-6.7161, -4.1361e-02, 2.2013e-02, -5.5531e-03, -1.9052e-03, -4.5824e-04, 1.6072e-04, 2.6785e-04),
    10: (-3.3509, -6.8533e-02, 1.6622e-02, -5.2166e-03, -8.601e-04, 2.2821e-04, 1.0414e-04, -1.1189e-05),
    11: (19.717, -6.0501e-03, -1.1032e-02, 3.5373e-04, 2.4111e-04, 2.9189e-05, 6.1545e-06, 1.2728e-06),
    12: (-2.6742, -5.3305e-02, 7.4048e-03, 1.2295e-03, -8.4119e-05, -3.6153e-05, -5.6002e-06, 1.2279e-06),
    13: (0.14169, -6.3052e-02, 1.5426e-02, -1.9123e-03, 1.0602e-05, 9.1788e-06, 6.7453e-07, -1.2249e-07),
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
