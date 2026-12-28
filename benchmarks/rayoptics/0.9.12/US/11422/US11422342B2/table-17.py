"""US11422342B2/table-17: miniature camera lens, 6 elements, 3.401 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.401 / 1.8
HALF_FIELD = 42.18

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.29, None),  # 1: stop
    (1.545, 0.537, (1.5463, 55.99)),
    (3.302, 0.07, None),
    (2.88, 0.222, (1.6672, 20.41)),
    (2.36, 0.188, None),  # 5
    (6.311, 0.303, (1.5463, 55.99)),
    (19.204, 0.158, None),
    (3.305, 0.287, (1.6403, 23.97)),
    (2.659, 0.163, None),
    (-7.151, 0.821, (1.5463, 55.99)),  # 10
    (-0.866, 0.168, None),
    (-9.115, 0.42, (1.537, 56.12)),
    (0.983, 0.555, None),
    (0.0, 0.2, (1.5168, 64.17)),
    (0.0, 0.34, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.40936, -2.8262e-02, 6.7159e-02, -3.4631e-01, 9.843e-01, -1.6333e+00, 1.3772e+00, -4.744e-01),
    3: (-34.724, -1.2634e-01, 4.6275e-02, 6.8349e-01, -2.5632e+00, 4.1491e+00, -3.2513e+00, 9.5586e-01),
    4: (-0.95309, -3.2513e-01, 1.4887e-01, 1.3233e+00, -4.5584e+00, 6.9938e+00, -5.1634e+00, 1.4066e+00),
    5: (-2.3312, -1.5072e-01, 1.1339e-01, 6.4405e-01, -2.1953e+00, 3.001e+00, -1.8736e+00, 4.0567e-01),
    6: (-4.2288, -2.1232e-02, -2.5099e-01, 6.4822e-01, -1.2497e+00, 1.0743e+00, -8.7777e-01, 6.9492e-01),
    7: (90.004, -8.1921e-02, -7.3063e-01, 3.2637e+00, -7.7674e+00, 1.0201e+01, -7.3115e+00, 2.3352e+00),
    8: (0.31551, -3.6381e-01, -9.4468e-02, 5.9208e-01, -8.0817e-01, 4.1455e-01, 1.2343e-01, -1.3501e-01),
    9: (-43.045, 3.5704e-02, -5.9054e-01, 1.0846e+00, -1.2265e+00, 8.8634e-01, -3.4631e-01, 5.3914e-02),
    10: (19.58, 4.5493e-02, -4.2599e-02, -1.6552e-01, 2.6702e-01, -1.3999e-01, 3.0106e-02, -2.222e-03),
    11: (-4.5588, -2.4452e-01, 4.059e-01, -5.2475e-01, 4.1678e-01, -1.7369e-01, 3.5821e-02, -2.9282e-03),
    12: (22.939, -1.599e-01, 7.3793e-02, -5.8567e-02, 3.939e-02, -1.2632e-02, 1.9003e-03, -1.0858e-04),
    13: (-7.3816, -1.0675e-01, 5.3777e-02, -2.2376e-02, 5.8797e-03, -9.0635e-04, 7.2237e-05, -2.24e-06),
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
