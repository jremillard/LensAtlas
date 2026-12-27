"""US12032128B2/embodiment-1: miniature camera lens, 8 elements, 8.132 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 8.132 / 2.4
HALF_FIELD = 20.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.3, None),  # 1: stop
    (2.887, 0.835, (1.5444, 55.82)),
    (26.932, 0.05, None),
    (6.099, 0.337, (1.661, 20.53)),
    (7.534, 0.385, None),  # 5
    (19.678, 0.492, (1.5444, 55.82)),
    (-8.35, 0.179, None),
    (-3.002, 0.3, (1.64, 23.54)),
    (11.532, 0.624, None),
    (3.578, 0.363, (1.5661, 37.71)),  # 10
    (5.562, 1.438, None),
    (-8.49, 0.304, (1.5444, 55.82)),
    (-5.269, 0.062, None),
    (-8.859, 1.093, (1.661, 20.53)),
    (-4.484, 0.33, None),  # 15
    (4.786, 0.311, (1.5346, 55.69)),
    (1.862, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.902, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.035834, 6.8568e-04, 1.0611e-04, 8.9128e-04, -3.9861e-05, -8.9248e-04, 8.7506e-04, -3.8092e-04, 8.2535e-05, -7.4046e-06),
    3: (99.0, -5.3708e-02, 1.3561e-01, -1.755e-01, 1.3635e-01, -6.5279e-02, 1.911e-02, -3.2162e-03, 2.5836e-04, -4.8507e-06),
    4: (-25.926, -4.1232e-02, 1.2532e-01, -1.5092e-01, 8.6179e-02, -1.1558e-02, -1.3272e-02, 7.9803e-03, -1.8319e-03, 1.6005e-04),
    5: (-13.148, -1.0086e-02, 2.5927e-02, -1.3884e-02, -3.831e-02, 7.2139e-02, -5.5084e-02, 2.2211e-02, -4.6858e-03, 4.1064e-04),
    6: (-99.0, -2.146e-02, 1.8065e-02, -7.3372e-03, -1.8628e-02, 5.2436e-02, -5.355e-02, 2.7857e-02, -7.4205e-03, 8.0585e-04),
    7: (18.69, -3.4143e-02, 3.9184e-02, -4.607e-02, 4.9336e-02, -2.1994e-02, -9.3639e-03, 1.5211e-02, -6.373e-03, 9.2808e-04),
    8: (-2.8833, 5.4566e-02, -4.8446e-02, -2.2442e-02, 9.8657e-02, -1.283e-01, 9.4692e-02, -4.093e-02, 9.5445e-03, -9.2088e-04),
    9: (68.705, 5.9585e-02, -5.5783e-02, -1.6451e-02, 9.8282e-02, -1.4856e-01, 1.3373e-01, -7.3747e-02, 2.2776e-02, -3.036e-03),
    10: (-37.167, 5.3902e-02, -1.0424e-01, 1.2741e-01, -1.2311e-01, 8.3221e-02, -3.6573e-02, 9.8581e-03, -1.4818e-03, 9.3745e-05),
    11: (-73.793, 1.6734e-02, -3.7476e-02, 3.1682e-02, -1.3263e-02, -7.0083e-03, 1.3443e-02, -7.8145e-03, 2.1118e-03, -2.2597e-04),
    12: (19.251, -1.553e-02, -1.3678e-02, 4.2005e-02, -5.5093e-02, 4.293e-02, -2.1574e-02, 6.6915e-03, -1.1376e-03, 7.963e-05),
    13: (0.28764, 9.1611e-02, -1.8815e-01, 2.2935e-01, -1.879e-01, 1.0578e-01, -4.0793e-02, 1.0164e-02, -1.4498e-03, 8.9004e-05),
    14: (-54.493, 8.3962e-02, -1.6109e-01, 1.7078e-01, -1.2715e-01, 6.6436e-02, -2.3957e-02, 5.6039e-03, -7.5817e-04, 4.4879e-05),
    15: (-0.22252, 2.7402e-02, -2.8945e-02, 1.449e-02, -5.1163e-03, 1.2592e-03, -2.2772e-04, 3.0073e-05, -2.6243e-06, 1.1316e-07),
    16: (-51.532, -1.0731e-01, 4.2277e-02, -1.2418e-02, 3.1194e-03, -7.4076e-04, 1.483e-04, -1.953e-05, 1.4051e-06, -4.1603e-08),
    17: (-8.1334, -8.5895e-02, 3.9198e-02, -1.3728e-02, 3.5268e-03, -6.6217e-04, 8.8097e-05, -7.7552e-06, 4.0127e-07, -9.1832e-09),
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
