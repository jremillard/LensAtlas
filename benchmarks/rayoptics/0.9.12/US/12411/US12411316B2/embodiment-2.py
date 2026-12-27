"""US12411316B2/embodiment-2: miniature camera lens, 7 elements, 4.73 mm, f/1.64. RayOptics 0.9.12.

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
EPD = 4.73 / 1.64
HALF_FIELD = 39.495

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.56, None),  # 1: stop
    (2.003, 0.838, (1.545, 55.81)),
    (7.839, 0.089, None),
    (4.266, 0.26, (1.67, 19.39)),
    (2.788, 0.359, None),  # 5
    (8.057, 0.24, (1.67, 19.39)),
    (14.627, 0.229, None),
    (-8.413, 0.594, (1.545, 55.81)),
    (-9.609, 0.04, None),
    (8.076, 0.4, (1.5661, 37.71)),  # 10
    (3.514, 0.198, None),
    (2.823, 0.747, (1.545, 55.81)),
    (-5.213, 0.56, None),
    (-6.771, 0.39, (1.5346, 55.69)),
    (2.343, 0.204, None),  # 15
    (0.0, 0.21, (1.5163, 64.14)),
    (0.0, 0.503, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, 5.8559e-03, -1.738e-02, 3.9278e-02, -5.1339e-02, 4.1459e-02, -2.0436e-02, 5.6363e-03, -6.8727e-04, 0.0),
    3: (0.0, -1.3395e-01, 2.4683e-01, -3.2095e-01, 3.0853e-01, -2.1228e-01, 9.779e-02, -2.7885e-02, 4.2982e-03, -2.6083e-04),
    4: (0.0, -2.1817e-01, 3.5005e-01, -3.8492e-01, 3.297e-01, -2.1684e-01, 1.0086e-01, -2.8159e-02, 3.4907e-03, 0.0),
    5: (0.0, -1.2508e-01, 1.4415e-01, 4.4522e-03, -2.4493e-01, 3.7697e-01, -2.9543e-01, 1.3412e-01, -3.4789e-02, 4.6865e-03),
    6: (0.0, -5.4304e-02, -5.95e-02, 2.504e-01, -6.2495e-01, 9.7575e-01, -9.707e-01, 5.8472e-01, -1.9167e-01, 2.6295e-02),
    7: (0.0, -2.2362e-02, -9.5462e-02, 2.8226e-01, -4.9868e-01, 5.4753e-01, -3.5539e-01, 1.1387e-01, -5.7477e-03, -3.5447e-03),
    8: (0.0, 3.6149e-03, 2.3864e-02, -3.2012e-01, 9.4654e-01, -1.5103e+00, 1.4467e+00, -8.3125e-01, 2.6236e-01, -3.4674e-02),
    9: (0.0, -1.4511e-01, 2.2514e-01, -2.9965e-01, 8.6301e-02, 1.9936e-01, -2.5073e-01, 1.3099e-01, -3.4194e-02, 3.6987e-03),
    10: (0.0, -2.7312e-01, 3.8568e-01, -4.0786e-01, 1.3203e-01, 1.4833e-01, -1.7897e-01, 8.2153e-02, -1.8223e-02, 1.6177e-03),
    11: (0.0, -2.4984e-01, 2.0113e-01, -1.3824e-01, 5.8973e-02, -1.4009e-02, 2.2933e-03, -4.4553e-04, 7.7796e-05, -5.7449e-06),
    12: (0.3642, -6.3181e-02, -2.7356e-02, 5.9232e-02, -5.6285e-02, 3.0825e-02, -1.0893e-02, 2.4063e-03, -2.9363e-04, 1.4864e-05),
    13: (0.0, 1.0691e-01, -1.0238e-01, 6.3412e-02, -2.5964e-02, 6.4188e-03, -8.9348e-04, 6.0719e-05, -9.7185e-07, -5.6747e-08),
    14: (0.0, -8.589e-02, -3.4738e-02, 3.75e-02, -1.1431e-02, 1.7935e-03, -1.5766e-04, 7.3421e-06, -1.3648e-07, -3.2008e-10),
    15: (-0.57954, -1.3951e-01, 4.0103e-02, -8.5018e-03, 1.0804e-03, -1.7781e-05, -1.8212e-05, 2.8342e-06, -1.7789e-07, 4.1733e-09),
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
