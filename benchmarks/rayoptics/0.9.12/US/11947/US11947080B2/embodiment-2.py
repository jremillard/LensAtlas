"""US11947080B2/embodiment-2: miniature camera lens, 7 elements, 6.637 mm, f/1.48. RayOptics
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
EPD = 6.637 / 1.48
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.867, None),  # 1: stop
    (3.223, 1.101, (1.5357, 74.64)),
    (12.627, 0.162, None),
    (7.014, 0.3, (1.67, 19.39)),
    (5.494, 0.853, None),  # 5
    (18.849, 0.284, (1.67, 19.39)),
    (8.663, 0.048, None),
    (19.773, 0.845, (1.5444, 55.82)),
    (-7.4, 0.809, None),
    (19.388, 0.625, (1.64, 23.54)),  # 10
    (19.146, 0.321, None),
    (8.276, 0.727, (1.5444, 55.82)),
    (54.622, 0.88, None),
    (-8.55, 0.734, (1.5444, 55.82)),
    (4.093, 0.349, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.161, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.3413, -1.4291e-03, -3.5011e-04, 9.2096e-05, -4.7313e-05, 5.0159e-06, 1.7299e-06, -8.3867e-07, 1.2765e-07, -7.8141e-09),
    3: (-14.182, -4.6115e-03, 2.1564e-03, -6.0744e-04, 1.0182e-04, -4.0139e-06, -3.5223e-06, 9.1473e-07, -9.1461e-08, 2.7365e-09),
    4: (8.8577, -1.1844e-02, 4.1861e-03, -1.5571e-03, 9.1151e-04, -5.2813e-04, 2.0623e-04, -4.8863e-05, 6.3902e-06, -3.5332e-07),
    5: (5.9087, -8.0343e-03, 2.029e-03, -2.3256e-05, -4.3353e-04, 3.0933e-04, -1.3626e-04, 3.7735e-05, -6.0703e-06, 4.3027e-07),
    6: (-200.0, -2.7181e-02, 5.5424e-03, -1.0634e-02, 9.2379e-03, -5.445e-03, 2.1507e-03, -5.3332e-04, 7.496e-05, -4.5324e-06),
    7: (-148.6, -1.183e-02, -1.4889e-04, -8.1569e-03, 7.1279e-03, -3.2541e-03, 9.4181e-04, -1.7551e-04, 1.9706e-05, -1.0151e-06),
    8: (73.818, -2.0255e-02, 2.2004e-02, -2.3319e-02, 1.5874e-02, -6.7138e-03, 1.7868e-03, -2.9377e-04, 2.7385e-05, -1.1094e-06),
    9: (-43.987, -2.3749e-02, 1.5886e-03, 3.0727e-03, -2.9567e-03, 1.5748e-03, -5.127e-04, 9.9336e-05, -1.0603e-05, 4.8417e-07),
    10: (-85.566, -3.2628e-03, -5.3101e-03, 6.7635e-04, 3.6361e-04, -2.1343e-04, 4.5665e-05, -4.1917e-06, 3.2308e-08, 1.224e-08),
    11: (5.8277, 2.8003e-03, -8.1346e-03, 1.4653e-03, 2.3406e-04, -1.8488e-04, 4.3861e-05, -5.4155e-06, 3.4696e-07, -9.0494e-09),
    12: (-2.0332, -3.5426e-03, -4.2355e-03, 1.6042e-04, 1.9571e-04, -4.0228e-05, 9.7959e-07, 5.5921e-07, -7.0779e-08, 2.6883e-09),
    13: (72.671, -5.137e-03, -4.2869e-04, -7.3107e-04, 2.9888e-04, -4.9782e-05, 4.3964e-06, -2.126e-07, 5.2073e-09, -4.8656e-11),
    14: (1.79, -4.0009e-02, 8.8532e-03, -1.632e-03, 2.4175e-04, -2.3144e-05, 1.3665e-06, -4.8483e-08, 9.5299e-10, -8.0041e-12),
    15: (-11.774, -1.6752e-02, 3.2861e-03, -4.3245e-04, 3.9314e-05, -2.5018e-06, 1.088e-07, -3.0858e-09, 5.1364e-11, -3.7758e-13),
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
