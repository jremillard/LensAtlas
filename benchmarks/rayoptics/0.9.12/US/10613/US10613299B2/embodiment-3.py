"""US10613299B2/embodiment-3: miniature camera lens, 6 elements, 3.803 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.803 / 2.1
HALF_FIELD = 38.225

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (2.016, 0.24, (1.9229, 20.88)),
    (1.434, 0.05, None),
    (1.359, 0.624, (1.5445, 55.99)),
    (-14.154, 0.498, None),  # 5
    (5.896, 0.211, (1.651, 21.51)),
    (3.371, 0.332, None),
    (-2.128, 0.584, (1.5352, 56.09)),
    (-1.327, 0.035, None),
    (9.911, 0.462, (1.882, 37.22)),  # 10
    (-251.367, 0.649, None),
    (-2.886, 0.24, (1.5352, 56.09)),
    (3.092, 0.19, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-11.367, 4.1563e-02, -6.9776e-02, -6.114e-02, 1.0157e-01, 1.9652e-02, -1.4043e-01, 8.0547e-02),
    3: (-8.1833, 3.641e-02, -2.9444e-02, -1.3131e-01, 1.063e-01, 3.2341e-02, -8.7878e-02, 4.1445e-02),
    4: (-7.4579, 1.3092e-01, 5.3152e-03, -7.7285e-02, 6.3922e-02, 1.1518e-02, -2.5121e-02, 4.559e-03),
    5: (0.0, -3.8749e-02, 2.5202e-02, 4.2027e-02, -2.7929e-02, 4.762e-03, -1.2179e-02, 2.2511e-03),
    6: (-37.555, -2.8964e-01, 1.7223e-02, 5.0649e-02, -1.0176e-01, 3.5708e-02, 1.4104e-01, -1.0944e-01),
    7: (-15.773, -2.0875e-01, 4.7881e-02, -2.6756e-02, 4.0085e-03, 1.8882e-02, 4.7143e-03, -5.0193e-04),
    8: (1.918, 5.0224e-02, -8.4401e-03, -1.3159e-02, -2.1764e-03, 1.9737e-03, 6.0462e-03, 5.6113e-03),
    9: (-2.2141, -6.2602e-02, 2.0191e-02, 9.811e-03, -1.8583e-03, -7.101e-04, 3.4621e-04, 9.4434e-05),
    10: (0.0, -3.9372e-02, 1.3343e-02, -1.6545e-03, -7.3349e-04, 6.7832e-05, 4.0915e-05, -9.3459e-06),
    11: (0.0, -2.0898e-02, 1.24e-03, 9.2098e-04, -9.165e-05, -4.6299e-05, -5.6154e-06, 2.7418e-06),
    12: (-5.6216, -5.7553e-02, 5.3114e-03, 1.0581e-03, 4.2995e-05, 7.4537e-06, -1.0879e-06, -6.979e-07),
    13: (-15.965, -3.8418e-02, 4.3715e-03, -4.8607e-05, -4.1205e-05, -3.5144e-06, 4.1445e-07, 3.303e-08),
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
