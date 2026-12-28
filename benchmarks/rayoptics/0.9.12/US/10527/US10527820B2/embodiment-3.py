"""US10527820B2/embodiment-3: miniature camera lens, 6 elements, 3.868 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.868 / 2.1
HALF_FIELD = 38.17

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (2.478, 0.23, (1.6397, 23.53)),
    (1.491, 0.03, None),
    (1.5018, 0.65, (1.5445, 55.99)),
    (-9.6667, 0.54, None),  # 5
    (9.4127, 0.23, (1.6713, 19.24)),
    (4.8544, 0.393, None),
    (-1.7207, 0.502, (1.816, 46.62)),
    (-2.5044, 0.03, None),
    (1.7919, 0.882, (1.5352, 56.09)),  # 10
    (-4.9854, 0.7, None),
    (-2.1007, 0.23, (1.883, 40.95)),
    (15.2758, 0.098, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-10.267, -4.23e-02, 1.1534e-02, -2.9806e-02, -1.1377e-01, 2.5954e-01, -2.0832e-01, 6.1157e-02),
    3: (-9.1938, -1.2561e-02, 2.9788e-02, -2.4053e-01, 3.9314e-01, -3.4672e-01, 1.6792e-01, -3.5702e-02),
    4: (-8.6203, 7.2309e-02, 2.5071e-02, -1.1386e-01, 1.6224e-01, -7.9769e-02, -9.6157e-03, 1.6018e-02),
    5: (-50.161, -5.9387e-02, 1.5626e-02, 8.1821e-02, -2.1492e-01, 3.0971e-01, -2.2415e-01, 6.5863e-02),
    6: (12.087, -2.4604e-01, -6.2316e-02, 8.2624e-02, 1.6304e-02, -4.3519e-02, 2.6756e-02, -4.1053e-03),
    7: (-23.539, -1.5106e-01, -4.1941e-02, 3.8283e-02, 2.1107e-02, -3.17e-03, -2.0113e-02, 9.7288e-03),
    8: (0.58815, 1.6877e-01, -1.5691e-01, 5.7074e-02, 1.3792e-02, -6.1449e-03, -4.9875e-03, 2.2696e-03),
    9: (0.20657, -6.8202e-02, 2.0672e-02, -6.0535e-03, 5.6593e-04, 5.4851e-04, 2.8478e-04, -1.0142e-04),
    10: (-9.0403, -2.4266e-02, 8.3066e-03, -2.4494e-03, -4.1765e-04, 1.3262e-04, 4.9175e-05, -1.1151e-05),
    11: (4.5734, 6.6743e-02, -2.6698e-02, 3.1698e-03, 3.1145e-04, -1.5437e-04, -2.5996e-05, 1.1451e-05),
    12: (-1.8606, -2.3404e-02, 5.5842e-03, -2.7785e-04, -3.1063e-04, -2.8329e-05, 3.4326e-06, 3.4965e-06),
    13: (10.541, -4.1576e-02, 8.2124e-03, -9.7175e-04, 4.0931e-05, 4.8123e-07, 1.4028e-07, -1.6065e-08),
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
