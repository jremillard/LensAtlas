"""US11460663B2/embodiment-1: miniature camera lens, 6 elements, 3.297 mm, f/2.21. RayOptics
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
EPD = 3.297 / 2.21
HALF_FIELD = 44.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.075, None),  # 1: stop
    (2.691, 0.22, (1.5445, 55.99)),
    (3.481, 0.03, None),
    (1.908, 0.379, (1.5445, 55.99)),
    (8.891, 0.224, None),  # 5
    (-4.504, 0.22, (1.6613, 20.37)),
    (-4.531, 0.302, None),
    (-2.88, 0.416, (1.5352, 56.09)),
    (-1.87, 0.206, None),
    (-0.799, 0.273, (1.6713, 19.24)),  # 10
    (-1.22, 0.044, None),
    (1.146, 0.892, (1.5352, 56.09)),
    (1.193, 0.992, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (3.0837, -1.7702e-02, 1.0854e-01, 2.7953e-01, -1.0267e+00, -1.2663e+00, 6.6233e+00, -5.6645e+00),
    3: (16.343, 1.3012e-01, 2.5171e-01, -8.5926e-01, -4.9229e-01, 1.6696e+00, 5.3213e+00, -1.3663e+01),
    4: (1.7924, 1.0946e-01, -7.2541e-02, -5.2493e-01, -5.4097e-01, 1.4694e+00, 3.4346e+00, -1.3045e+01),
    5: (-47.828, -1.2813e-01, -2.3021e-01, -1.5696e-01, 3.7193e-01, 5.7988e-03, -3.9092e+00, 5.4055e+00),
    6: (2.8482, -1.3501e-01, -1.1075e-01, 4.8914e-02, 4.2285e-01, 5.9007e-01, 1.2767e+00, -1.9472e+00),
    7: (5.6131, -4.0761e-02, -2.9953e-02, 2.0512e-01, 1.9275e-01, -2.6581e-01, 6.0391e-01, -1.6028e-01),
    8: (-3.6777, -1.3104e-01, 7.6169e-02, -2.3262e-02, -4.0352e-02, 2.8645e-02, 1.4532e-01, -2.0328e-01),
    9: (1.3197, -9.7756e-02, 5.3622e-02, 2.2143e-02, 2.2468e-03, 1.9141e-03, -2.7422e-03, -4.3173e-04),
    10: (-5.8721, -6.9399e-02, -2.3749e-02, -4.4376e-03, -4.0307e-03, -6.7442e-03, -2.3619e-03, -2.939e-03),
    11: (-5.1457, 1.8616e-02, -2.6319e-02, -1.3597e-03, 9.1307e-04, 5.8406e-04, 2.4644e-04, -8.0971e-06),
    12: (-8.7728, -7.4511e-02, 1.1184e-02, 1.4109e-04, -4.6329e-05, -5.1691e-06, -2.031e-06, 3.3132e-07),
    13: (-5.0473, -4.1075e-02, 7.1134e-03, -1.0232e-03, 5.204e-05, -1.4105e-07, -4.1703e-08, 8.3734e-09),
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
