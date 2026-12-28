"""US11372205B2/embodiment-1: miniature camera lens, 6 elements, 3.5 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.5 / 1.8
HALF_FIELD = 41.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.268, None),  # 1: stop
    (1.981, 0.351, (1.5445, 55.99)),
    (2.619, 0.131, None),
    (1.873, 0.354, (1.6614, 20.41)),
    (1.722, 0.139, None),  # 5
    (3.881, 0.553, (1.5445, 55.99)),
    (10.1, 0.137, None),
    (3.704, 0.261, (1.6355, 23.97)),
    (2.564, 0.182, None),
    (-14.616, 0.615, (1.5445, 55.99)),  # 10
    (-1.316, 0.915, None),
    (-25.0, 0.358, (1.5352, 56.12)),
    (2.021, 0.555, None),
    (0.0, 0.2, (1.5168, 64.17)),
    (0.0, 0.151, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.8681, -3.9537e-02, 3.1144e-02, -4.029e-02, 2.2024e-02, 0.0, 0.0, 0.0),
    3: (-8.3462, -9.9746e-02, 1.3823e-01, -5.6366e-02, 2.0363e-02, 0.0, 0.0, 0.0),
    4: (0.47998, -2.4513e-01, 1.2755e-01, -1.6705e-01, 2.7963e-01, -2.3705e-01, 4.5453e-02, 0.0),
    5: (-1.2496, -8.3899e-02, -6.4699e-02, 1.6055e-01, -1.0305e-01, 0.0, 0.0, 0.0),
    6: (-4.0025, 9.8462e-03, -2.5007e-02, -6.0924e-02, 7.4905e-02, -3.8594e-02, 0.0, 0.0),
    7: (-9.8193, -9.6902e-02, 2.3212e-02, -5.7594e-02, -2.308e-02, 4.765e-02, -1.3472e-02, 0.0),
    8: (-10.0, -3.6537e-01, 3.1922e-01, -5.1889e-01, 5.6427e-01, -2.5471e-01, 3.2638e-02, 0.0),
    9: (-11.887, -2.6567e-01, 3.5816e-01, -5.5133e-01, 5.2335e-01, -2.341e-01, 3.7875e-02, 0.0),
    10: (25.0, -6.3369e-02, 1.3629e-01, -1.8191e-01, 1.1749e-01, -2.8868e-02, 0.0, 0.0),
    11: (-5.2015, -1.9265e-01, 1.9219e-01, -1.4819e-01, 9.8887e-02, -4.1303e-02, 1.0358e-02, -1.2853e-03),
    12: (25.0, -6.5827e-02, 1.1223e-02, 6.7074e-04, -2.1735e-04, 5.6737e-06, 4.6438e-07, 0.0),
    13: (-5.0649, -5.9522e-02, 2.0689e-02, -6.2424e-03, 1.3044e-03, -1.7148e-04, 1.2809e-05, -4.1234e-07),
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
