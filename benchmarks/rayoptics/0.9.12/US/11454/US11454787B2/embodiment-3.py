"""US11454787B2/embodiment-3: wide-angle lens, 8 elements, 7.566 mm, f/1.95. RayOptics 0.9.12.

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
EPD = 7.566 / 1.95
HALF_FIELD = 45.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.396, None),  # 1: stop
    (3.591, 0.309, (1.545, 55.81)),
    (4.027, 0.381, None),
    (6.752, 0.23, (1.6701, 19.39)),
    (6.594, 0.031, None),  # 5
    (7.071, 0.993, (1.545, 55.81)),
    (-10.903, 0.123, None),
    (15.155, 0.26, (1.6701, 19.39)),
    (8.191, 0.998, None),
    (38.327, 0.271, (1.661, 20.53)),  # 10
    (26.038, 0.502, None),
    (5.763, 0.438, (1.5661, 37.71)),
    (4.029, 0.612, None),
    (3.36, 1.241, (1.545, 55.81)),
    (14.259, 1.747, None),  # 15
    (-4.414, 0.688, (1.545, 55.81)),
    (14.178, 0.383, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.224, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.4951, 5.2438e-04, -2.7141e-03, 2.4337e-03, -2.3164e-03, 1.37e-03, -5.2841e-04, 1.2691e-04, -1.6915e-05, 9.3836e-07),
    3: (-0.57069, -1.5843e-03, -4.6937e-03, 4.6431e-03, -4.0991e-03, 2.4001e-03, -9.2496e-04, 2.2415e-04, -2.9764e-05, 1.5697e-06),
    4: (9.5923, -9.8726e-03, -1.2976e-02, 1.0036e-02, -4.1393e-03, 5.7816e-04, 2.4344e-04, -1.3316e-04, 2.5836e-05, -1.9831e-06),
    5: (-15.397, 2.8011e-02, -5.8153e-02, 5.2021e-02, -2.6703e-02, 8.1331e-03, -1.3791e-03, 9.6628e-05, 3.5631e-06, -6.8902e-07),
    6: (10.039, 2.8001e-02, -5.5388e-02, 4.895e-02, -2.4661e-02, 7.0064e-03, -9.4483e-04, -1.308e-05, 1.9564e-05, -1.6971e-06),
    7: (-0.25782, -4.2259e-03, -5.9672e-03, 6.6321e-03, -4.0459e-03, 1.6561e-03, -4.5895e-04, 8.2216e-05, -8.6196e-06, 4.003e-07),
    8: (36.316, 2.9031e-03, -8.8694e-03, 7.9332e-03, -3.7859e-03, 1.1347e-03, -2.133e-04, 2.3292e-05, -1.2478e-06, 1.8195e-08),
    9: (7.7795, 4.4126e-03, -5.5516e-03, 3.8503e-03, -1.4416e-03, 2.8488e-04, -1.4191e-05, -5.5565e-06, 1.0902e-06, -6.2676e-08),
    10: (61.616, 1.0193e-02, -1.8278e-02, 7.8617e-03, -1.7316e-03, 1.1215e-05, 9.779e-05, -2.5668e-05, 2.9182e-06, -1.2921e-07),
    11: (95.335, 1.5724e-02, -2.1486e-02, 9.0084e-03, -2.3574e-03, 3.5421e-04, -2.0487e-05, -2.0218e-06, 3.924e-07, -1.7508e-08),
    12: (-58.976, 9.6722e-03, -3.6597e-03, 8.8906e-04, -2.0951e-04, 4.2151e-05, -6.5622e-06, 6.6163e-07, -3.7311e-08, 8.8747e-10),
    13: (-28.461, -1.3053e-02, 5.0271e-03, -1.6276e-03, 3.5613e-04, -5.3093e-05, 5.1261e-06, -3.1049e-07, 1.0977e-08, -1.7533e-10),
    14: (-8.5921, -1.1472e-03, -1.9873e-04, -6.4265e-05, 9.0357e-08, 1.6883e-06, -3.3258e-07, 3.1413e-08, -1.4271e-09, 2.5027e-11),
    15: (6.3772, -3.3099e-04, -8.8394e-05, -7.1097e-05, 9.1274e-06, -5.4995e-07, 2.4281e-08, -9.1528e-10, 2.2786e-11, -2.4346e-13),
    16: (-0.59548, -1.1774e-02, 1.5259e-03, -1.0714e-04, 1.0414e-05, -8.5994e-07, 4.2462e-08, -1.1885e-09, 1.7602e-11, -1.0748e-13),
    17: (3.4972, -6.9726e-03, 1.6418e-04, 2.9621e-05, -3.772e-06, 2.2262e-07, -7.8705e-09, 1.6767e-10, -1.9634e-12, 9.6102e-15),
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
