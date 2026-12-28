"""US11693220B2/embodiment-2: miniature camera lens, 8 elements, 8.34 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 8.34 / 2.4
HALF_FIELD = 20.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.485, None),  # 1: stop
    (3.293, 0.716, (1.5444, 55.82)),
    (15.491, 0.048, None),
    (12.416, 0.33, (1.661, 20.53)),
    (7.812, 0.045, None),  # 5
    (4.057, 0.751, (1.5444, 55.82)),
    (9.723, 0.504, None),
    (-5.144, 0.35, (1.64, 23.54)),
    (-11.781, 0.498, None),
    (4.399, 0.31, (1.5661, 37.71)),  # 10
    (4.009, 0.669, None),
    (-22.664, 0.407, (1.5444, 55.82)),
    (-11.637, 0.271, None),
    (-8.526, 1.198, (1.661, 20.53)),
    (-7.222, 0.845, None),  # 15
    (-18.0, 0.5, (1.5346, 55.69)),
    (5.879, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.79, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.031362, -4.1648e-04, 1.1126e-04, 1.4974e-05, 4.8721e-06, 1.4544e-06, 2.7757e-07, -4.4213e-08),
    3: (54.147, -1.9566e-03, 2.1422e-05, 3.4098e-05, 1.4251e-05, 4.4362e-06, 8.7726e-07, 1.6449e-07),
    4: (-22.133, -6.0547e-04, 4.9543e-05, 5.3057e-05, 1.6066e-05, 4.1324e-06, 1.2226e-06, 2.4299e-07),
    5: (1.9701, 6.3201e-04, -9.8909e-05, -3.9924e-05, -2.2343e-06, 8.8284e-07, 9.9369e-08, 2.8752e-07),
    6: (0.81943, 3.4442e-03, 2.497e-04, -3.4273e-06, -5.7989e-06, 1.0526e-06, 9.3185e-08, -7.6649e-07),
    7: (-26.45, -3.5517e-03, -6.0078e-04, 4.3899e-05, 1.2694e-07, -1.7059e-05, -8.4553e-06, -1.5715e-06),
    8: (4.9795, -2.1171e-04, -5.2342e-04, -2.7395e-06, -5.3367e-05, -2.4434e-05, -3.6312e-06, 2.1076e-06),
    9: (13.182, -5.9187e-04, -7.1525e-04, -4.0272e-04, -3.6693e-05, 5.7951e-06, 2.7459e-06, 6.3423e-07),
    10: (-11.554, -2.843e-03, -7.448e-04, 8.8858e-05, 6.6013e-05, 2.206e-05, 4.1248e-06, -5.5407e-06),
    11: (-9.2192, -1.6758e-03, -5.5664e-04, 4.6301e-04, 1.408e-04, 1.3456e-05, -2.1801e-06, 2.1908e-06),
    12: (79.305, -1.2879e-02, -4.647e-03, -4.8646e-04, -1.5501e-04, -5.2278e-05, 3.2317e-06, 1.1794e-05),
    13: (20.285, -2.9281e-03, -3.0695e-03, -1.0268e-03, -1.1461e-04, 2.1574e-05, 1.3489e-05, 4.8193e-06),
    14: (16.989, -8.5472e-03, -2.8199e-03, -8.6549e-04, -6.103e-05, 3.0449e-06, 6.8377e-06, 4.8907e-06),
    15: (3.4937, -4.7572e-04, -2.7929e-03, 1.8116e-04, 2.2343e-05, 1.5322e-06, 7.8697e-08, -1.327e-08),
    16: (26.986, -2.2396e-02, 1.8134e-03, 2.4558e-05, 3.8456e-07, 1.6047e-07, 8.5545e-09, -3.2591e-09),
    17: (-20.858, -2.1778e-02, 1.1054e-03, -1.7624e-06, -4.3188e-06, -2.9951e-07, 3.5829e-09, 4.1973e-09),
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
