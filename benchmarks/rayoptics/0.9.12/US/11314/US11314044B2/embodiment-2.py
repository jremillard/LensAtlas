"""US11314044B2/embodiment-2: wide-angle lens, 6 elements, 3.205 mm, f/2.03. RayOptics 0.9.12.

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
EPD = 3.205 / 2.03
HALF_FIELD = 45.23

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.02, None),  # 1: stop
    (5.461, 0.273, (1.5445, 55.99)),
    (9.609, 0.029, None),
    (2.159, 0.528, (1.5445, 55.99)),
    (-13.142, 0.163, None),  # 5
    (25.048, 0.21, (1.6613, 20.37)),
    (4.175, 0.334, None),
    (-3.323, 0.403, (1.5352, 56.09)),
    (-1.932, 0.112, None),
    (-0.795, 0.301, (1.6713, 19.24)),  # 10
    (-1.155, 0.03, None),
    (1.044, 0.896, (1.5352, 56.09)),
    (1.071, 1.01, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-19.928, -1.4469e-01, -6.5978e-02, 8.258e-02, 1.2795e-01, -8.7378e-01, 1.4966e+00, -8.3992e-01),
    3: (-135.85, -2.9856e-01, 2.2272e-01, -1.5525e-01, -4.561e-02, 3.3503e-01, -4.3228e-01, 2.1092e-01),
    4: (-8.2808, -1.3253e-03, 1.4418e-01, -1.2136e-01, -8.4051e-02, 3.8686e-02, 8.7306e-02, -8.211e-02),
    5: (-50.486, -1.1765e-02, -8.6598e-02, -1.9677e-01, 1.8084e-01, 3.2683e-02, 7.8589e-03, -5.8851e-02),
    6: (143.67, -1.3514e-01, -1.3743e-01, -6.7162e-02, 2.3108e-01, 1.724e-01, -7.4577e-02, -9.816e-02),
    7: (3.3828, -5.2292e-02, -7.2837e-02, 2.412e-02, 8.5914e-02, 2.1713e-02, -4.116e-02, 1.7283e-02),
    8: (-0.69174, -1.2303e-01, 3.6951e-02, 1.5255e-02, -4.7023e-02, -2.8868e-02, 7.9846e-02, 1.591e-03),
    9: (1.527, -1.0901e-01, 5.609e-02, 2.6385e-02, 1.0652e-02, 1.32e-02, 5.6361e-03, -3.187e-03),
    10: (-5.9957, -5.5761e-03, 5.5509e-03, 9.072e-03, -1.6546e-03, -5.1269e-03, -1.6705e-03, 1.0619e-03),
    11: (-3.7752, 4.2478e-02, -1.704e-02, -1.4345e-03, 3.366e-04, 1.7373e-04, 3.4751e-05, -5.0747e-05),
    12: (-7.0924, -7.2607e-02, 1.1081e-02, 1.3028e-04, -4.471e-05, -5.3835e-06, -2.0554e-06, 3.2409e-07),
    13: (-4.3575, -3.8288e-02, 6.8664e-03, -9.4569e-04, 5.2929e-05, -4.6754e-07, -7.0713e-08, 8.3637e-09),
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
