"""US11314056B2/embodiment-1: miniature camera lens, 6 elements, 3.714 mm, f/1.87. RayOptics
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
EPD = 3.714 / 1.87
HALF_FIELD = 39.485

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.362, None),  # 1: stop
    (1.475, 0.601, (1.5462, 55.95)),
    (3.666, 0.07, None),
    (3.048, 0.235, (1.6682, 20.4)),
    (2.57, 0.343, None),  # 5
    (41.58, 0.366, (1.5462, 55.95)),
    (41.45, 0.115, None),
    (35.831, 0.281, (1.6682, 20.4)),
    (11.505, 0.241, None),
    (14.255, 0.494, (1.5462, 55.95)),  # 10
    (-1.75, 0.317, None),
    (-10.61, 0.531, (1.5142, 56.26)),
    (1.408, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.357, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.016429, -8.830139e-03, 4.6684942e-02, -1.39909775e-01, 2.75647766e-01, -3.32531097e-01, 2.20241873e-01, -6.4842955e-02),
    3: (-13.486, -2.29318918e-01, 4.282705e-01, -4.76994711e-01, 3.29758619e-01, -1.46290344e-01, 5.1533331e-02, -2.1522292e-02),
    4: (-5.5691, -3.34274485e-01, 5.74573739e-01, -4.2535143e-01, 3.4023259e-02, 1.96207521e-01, -8.7443985e-02, -1.2545931e-02),
    5: (0.13246, -1.82778529e-01, 4.50690293e-01, -7.82030125e-01, 1.547107532e+00, -2.193787325e+00, 1.786698909e+00, -5.64384916e-01),
    6: (-2463.9, -1.31930758e-01, -5.6599412e-02, 2.84066831e-01, -9.58004217e-01, 1.481669939e+00, -1.210901852e+00, 4.25875438e-01),
    7: (-5110.1, -2.57289546e-01, -2.16693724e-01, 1.203267856e+00, -2.451029573e+00, 2.440640555e+00, -1.190735865e+00, 2.0989824e-01),
    8: (-1860.5, -4.30600618e-01, 1.30995575e-01, 1.59009242e-01, 5.33324412e-01, -1.902256565e+00, 1.87251247e+00, -6.34788538e-01),
    9: (38.947, -3.23345393e-01, 3.1621538e-02, 3.43495315e-01, -4.08206348e-01, 1.84535426e-01, -2.9211201e-02, 1.697974e-03),
    10: (90.261, -1.587487e-02, -1.53985688e-01, -5.9134765e-02, 3.33606133e-01, -3.32062858e-01, 1.40159831e-01, -2.1607415e-02),
    11: (-6.5119, -1.8808168e-02, -2.2387914e-02, -9.6095537e-02, 1.49722373e-01, -7.7197675e-02, 1.7417361e-02, -1.47034e-03),
    12: (20.892, -3.06554457e-01, 1.35063007e-01, 3.472994e-03, -1.5140928e-02, 4.15e-03, -4.73e-04, 2.02e-05),
    13: (-5.8842, -1.82665585e-01, 1.18070238e-01, -5.0585734e-02, 1.397533e-02, -2.43e-03, 2.38e-04, -9.84e-06),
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
