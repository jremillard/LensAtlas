"""US11885933B2/embodiment-2: miniature camera lens, 9 elements, 7.461 mm, f/2. RayOptics 0.9.12.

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
EPD = 7.461 / 2
HALF_FIELD = 38.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.529, None),  # 1: stop
    (3.264, 0.402, (1.5444, 55.82)),
    (3.798, 0.045, None),
    (3.663, 0.469, (1.5661, 37.71)),
    (-29.412, 0.045, None),  # 5
    (8.752, 0.265, (1.67, 19.39)),
    (3.487, 1.282, None),
    (-25.095, 0.877, (1.5438, 56.03)),
    (-8.172, 0.045, None),
    (71.942, 0.33, (1.661, 20.53)),  # 10
    (50.11, 0.053, None),
    (-56.623, 0.33, (1.67, 19.39)),
    (66.402, 0.488, None),
    (3.58, 0.506, (1.5346, 55.69)),
    (5.48, 1.014, None),  # 15
    (95.662, 1.465, (1.5346, 55.69)),
    (94.747, 0.293, None),
    (17.28, 0.44, (1.5444, 55.82)),
    (3.154, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.211, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.20208, -1.9341e-03, 3.8799e-04, -5.1911e-04, 5.8084e-04, -4.6881e-04, 2.2708e-04, -6.5918e-05, 1.0524e-05, -7.2249e-07),
    3: (-9.9159, -4.8477e-05, -4.2809e-03, 1.4316e-04, 1.5857e-04, 8.6935e-05, -7.4265e-05, 1.7439e-05, -1.3032e-06, -2.7875e-08),
    4: (-8.021, 2.5588e-03, -4.2829e-03, -1.7785e-03, 8.7488e-04, -3.4021e-04, 1.6379e-04, -4.81e-05, 7.2411e-06, -4.5842e-07),
    5: (28.788, 1.7828e-02, -1.2893e-02, 6.1528e-03, -3.0718e-03, 1.2419e-03, -3.5915e-04, 6.9723e-05, -7.9483e-06, 3.7726e-07),
    6: (17.034, -6.3453e-03, 3.8477e-03, -1.8265e-03, 2.4005e-03, -1.5928e-03, 5.8234e-04, -1.3293e-04, 1.8093e-05, -1.1401e-06),
    7: (2.1472, -2.387e-02, 1.5215e-02, -1.0353e-02, 7.7405e-03, -4.806e-03, 2.0688e-03, -5.7864e-04, 9.3691e-05, -6.7463e-06),
    8: (-94.696, -9.5299e-03, -2.014e-03, 1.8497e-03, -1.512e-03, 9.0358e-04, -3.5272e-04, 8.5281e-05, -1.1483e-05, 6.5408e-07),
    9: (-11.731, -3.1339e-02, 1.7057e-02, -1.5608e-02, 9.6136e-03, -3.9358e-03, 1.0472e-03, -1.7424e-04, 1.6497e-05, -6.8526e-07),
    10: (99.0, -3.8312e-02, 1.9763e-02, -1.6746e-02, 9.8502e-03, -3.779e-03, 9.0936e-04, -1.3146e-04, 1.0263e-05, -3.2664e-07),
    11: (-85.937, -3.1505e-02, 1.0051e-02, -6.6253e-03, 3.4609e-03, -1.2275e-03, 2.7709e-04, -3.8058e-05, 2.8676e-06, -8.9726e-08),
    12: (27.141, -2.0811e-03, 1.0161e-02, -5.3159e-03, 1.5542e-03, -2.9479e-04, 3.7342e-05, -3.1366e-06, 1.6176e-07, -3.9372e-09),
    13: (99.0, -7.8124e-03, 1.2401e-02, -5.472e-03, 1.4093e-03, -2.3814e-04, 2.6819e-05, -1.9629e-06, 8.5057e-08, -1.656e-09),
    14: (-0.78722, -2.0456e-02, 7.2354e-03, -3.2894e-03, 9.857e-04, -2.1434e-04, 3.2459e-05, -3.2435e-06, 1.9133e-07, -5.0986e-09),
    15: (-6.5148, 3.5402e-03, 1.378e-04, -6.825e-04, 1.9077e-04, -3.2327e-05, 3.7025e-06, -2.7865e-07, 1.227e-08, -2.3492e-10),
    16: (97.34, -6.3713e-03, -3.6087e-05, -4.3534e-04, 1.9262e-04, -4.4071e-05, 5.8183e-06, -4.3475e-07, 1.7097e-08, -2.7593e-10),
    17: (99.0, 1.0158e-02, -4.6272e-03, 8.3369e-04, -9.6619e-05, 6.7563e-06, -2.4434e-07, 2.4537e-09, 8.8192e-11, -1.9605e-12),
    18: (6.9665, -2.7882e-02, 4.5495e-03, -4.6473e-04, 3.0023e-05, -1.0269e-06, 6.7587e-09, 6.8263e-10, -2.0886e-11, 1.8828e-13),
    19: (-0.72527, -4.2929e-02, 7.7986e-03, -1.0631e-03, 1.0153e-04, -6.5549e-06, 2.7537e-07, -7.1525e-09, 1.0385e-10, -6.4305e-13),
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
