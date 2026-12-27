"""US12105256B2/embodiment-3: wide-angle lens, 9 elements, 7.825 mm, f/1.95. RayOptics 0.9.12.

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
EPD = 7.825 / 1.95
HALF_FIELD = 45.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.423, None),  # 1: stop
    (3.364, 0.386, (1.545, 55.81)),
    (3.77, 0.317, None),
    (6.433, 0.289, (1.67, 19.39)),
    (4.846, 0.132, None),  # 5
    (4.926, 0.791, (1.545, 55.81)),
    (-23.107, 0.063, None),
    (8.078, 0.344, (1.5444, 55.82)),
    (13.823, 0.149, None),
    (10.744, 0.221, (1.661, 20.53)),  # 10
    (6.746, 0.974, None),
    (7.985, 0.344, (1.661, 20.53)),
    (6.873, 0.558, None),
    (5.286, 0.591, (1.661, 20.53)),
    (4.727, 0.561, None),  # 15
    (7.793, 1.546, (1.545, 55.81)),
    (-4.709, 0.173, None),
    (6.824, 0.419, (1.545, 55.81)),
    (1.658, 0.7, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.889, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.10903, -3.8411e-03, -1.8418e-04, -1.9226e-03, 1.4963e-03, -7.6772e-04, 2.3652e-04, -4.4484e-05, 4.7007e-06, -2.1215e-07),
    3: (-6.2862, 1.0536e-02, -3.3676e-03, -1.3655e-03, 1.4679e-03, -8.3819e-04, 2.7009e-04, -5.3705e-05, 6.3446e-06, -3.2786e-07),
    4: (3.3646, -2.063e-02, 2.6317e-03, -4.7539e-03, 4.0359e-03, -2.0541e-03, 6.4316e-04, -1.2022e-04, 1.2293e-05, -5.208e-07),
    5: (-36.316, 1.3416e-02, -1.951e-02, 1.0283e-02, -3.7292e-03, 8.835e-04, -1.3438e-04, 1.6384e-05, -2.0712e-06, 1.5257e-07),
    6: (-8.1511, -4.7064e-03, 3.3165e-03, -3.7497e-03, 2.875e-03, -1.2933e-03, 3.412e-04, -5.0996e-05, 3.8341e-06, -1.0574e-07),
    7: (81.041, -6.0675e-02, 5.1127e-02, -3.1493e-02, 1.4305e-02, -4.5615e-03, 9.7364e-04, -1.291e-04, 9.3393e-06, -2.716e-07),
    8: (-62.044, -3.3443e-02, 3.5109e-02, -2.1375e-02, 9.0456e-03, -2.9218e-03, 6.7597e-04, -1.0212e-04, 8.9794e-06, -3.4662e-07),
    9: (-60.354, 1.9136e-02, -1.6237e-02, 8.7005e-03, -3.6495e-03, 8.4417e-04, -8.8674e-05, 2.0483e-07, 7.1566e-07, -3.9527e-08),
    10: (14.215, 1.0981e-03, -4.1109e-03, 5.4577e-04, 1.4268e-03, -8.9245e-04, 2.6046e-04, -4.3217e-05, 3.9451e-06, -1.5569e-07),
    11: (6.1036, -7.5672e-03, 7.4972e-04, 1.095e-04, 2.6669e-04, -3.0457e-05, -3.1185e-05, 9.9348e-06, -1.1265e-06, 4.3883e-08),
    12: (-45.264, -2.0123e-03, -1.2889e-03, -5.8774e-04, 5.8217e-04, -2.4616e-04, 6.1051e-05, -9.6163e-06, 8.9021e-07, -3.686e-08),
    13: (-29.444, -5.2807e-03, 1.0014e-03, -1.87e-03, 9.9843e-04, -3.0707e-04, 5.8496e-05, -6.9782e-06, 4.8158e-07, -1.4544e-08),
    14: (-20.742, -1.4978e-03, 2.3052e-03, -1.954e-03, 7.2796e-04, -1.8295e-04, 3.0438e-05, -3.1661e-06, 1.8186e-07, -4.3154e-09),
    15: (-27.053, 4.8875e-03, -3.2324e-03, 1.0035e-03, -2.8107e-04, 5.2377e-05, -6.0973e-06, 4.2494e-07, -1.6195e-08, 2.5954e-10),
    16: (-61.962, 8.2898e-03, -4.9472e-03, 7.9871e-04, -1.2042e-04, 1.377e-05, -9.3387e-07, 3.508e-08, -6.7587e-10, 5.2164e-12),
    17: (-53.473, 2.7411e-02, -7.3996e-03, 9.1261e-04, -7.0466e-05, 3.5366e-06, -1.1246e-07, 2.1525e-09, -2.2437e-11, 9.7368e-14),
    18: (-99.0, -1.9493e-02, 2.1712e-03, -1.3991e-04, 5.9153e-06, -1.6419e-07, 2.9175e-09, -3.1562e-11, 1.8763e-13, -4.6731e-16),
    19: (-6.9235, -1.9429e-02, 2.4907e-03, -2.0054e-04, 1.0386e-05, -3.484e-07, 7.4356e-09, -9.6535e-11, 6.9148e-13, -2.0874e-15),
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
