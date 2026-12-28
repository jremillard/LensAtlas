"""US12158565B2/embodiment-1: miniature camera lens, 7 elements, 6.704 mm, f/2.04. RayOptics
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
EPD = 6.704 / 2.04
HALF_FIELD = 42.795

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.578, None),  # 1: stop
    (2.544, 0.805, (1.5444, 55.82)),
    (8.84, 0.333, None),
    (19.581, 0.35, (1.67, 19.39)),
    (6.741, 0.302, None),  # 5
    (18.215, 0.832, (1.5444, 55.82)),
    (-11.283, 0.208, None),
    (-7.426, 0.36, (1.661, 20.53)),
    (-47.491, 0.362, None),
    (6.092, 0.503, (1.6153, 25.94)),  # 10
    (35.667, 0.935, None),
    (5.183, 0.665, (1.6153, 25.94)),
    (4.319, 0.633, None),
    (-15.594, 0.61, (1.5444, 55.82)),
    (5.011, 0.319, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.372, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -1.755e-04, 2.4561e-03, -6.2271e-03, 9.0506e-03, -8.007e-03, 4.3628e-03, -1.4542e-03, 2.7203e-04, -2.2226e-05),
    3: (0.0, -9.6932e-03, 4.0134e-03, -5.393e-03, 4.7341e-03, -2.4391e-03, 6.3228e-04, -6.2386e-05, -1.9369e-06, 0.0),
    4: (0.0, -2.7999e-02, 1.0078e-02, 5.3894e-03, -9.2391e-03, 7.7431e-03, -3.9602e-03, 1.2052e-03, -1.9534e-04, 1.2533e-05),
    5: (0.0, -2.462e-02, 2.1452e-02, -2.5181e-02, 4.1357e-02, -4.2408e-02, 2.7179e-02, -1.0585e-02, 2.2984e-03, -2.125e-04),
    6: (0.0, -1.5747e-02, 1.1122e-02, -4.4628e-02, 7.668e-02, -7.9616e-02, 5.0756e-02, -1.9413e-02, 4.0801e-03, -3.6234e-04),
    7: (0.0, -8.9975e-03, 1.2282e-02, -3.274e-02, 3.9967e-02, -3.2092e-02, 1.6465e-02, -5.0607e-03, 8.407e-04, -5.8254e-05),
    8: (0.0, -2.9046e-02, 1.2797e-02, -6.5192e-03, 6.4101e-03, -7.3483e-03, 5.2421e-03, -1.9412e-03, 3.5337e-04, -2.5402e-05),
    9: (0.0, -4.9077e-02, 1.383e-02, -4.1353e-03, 1.8511e-03, -1.0487e-03, 5.2043e-04, -1.3842e-04, 1.7316e-05, -8.1141e-07),
    10: (0.0, -1.808e-02, -3.9099e-03, -2.7964e-03, 3.8859e-03, -2.5463e-03, 9.3172e-04, -1.9464e-04, 2.1682e-05, -9.8971e-07),
    11: (0.0, 1.2272e-03, -6.0186e-03, 7.4212e-04, 9.3612e-05, -1.0328e-04, 3.6813e-05, -6.1553e-06, 4.8702e-07, -1.4848e-08),
    12: (-1.0, -3.3261e-02, -1.1193e-03, -2.1428e-05, 2.7591e-04, -6.2072e-05, 6.3502e-06, -3.5107e-07, 1.027e-08, -1.2606e-10),
    13: (0.0, -2.9471e-02, -1.3347e-03, 8.4149e-04, -1.3107e-04, 1.2014e-05, -6.8702e-07, 2.1171e-08, -1.9304e-10, -3.1505e-12),
    14: (0.0, -4.9541e-02, 1.7439e-02, -3.6105e-03, 4.4289e-04, -3.3166e-05, 1.5461e-06, -4.4024e-08, 7.0332e-10, -4.8439e-12),
    15: (-1.0, -5.2381e-02, 1.3658e-02, -2.1607e-03, 2.1423e-04, -1.3878e-05, 5.8753e-07, -1.5631e-08, 2.368e-10, -1.557e-12),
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
