"""US11567296B2/embodiment-1: miniature camera lens, 4 elements, 2.712 mm, f/2.01. RayOptics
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
EPD = 2.712 / 2.01
HALF_FIELD = 39.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.135, None),  # 1: stop
    (1.502, 0.547, (1.5444, 55.82)),
    (10.851, 0.334, None),
    (-4.44, 0.381, (1.661, 20.53)),
    (8.928, 0.145, None),  # 5
    (-8.961, 0.755, (1.5444, 55.82)),
    (-0.664, 0.042, None),
    (3.165, 0.412, (1.5346, 55.69)),
    (0.6, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 0.524, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.6594, 9.5143e-02, 1.2954e-01, -1.5598e+00, 7.1079e+00, -2.0198e+01, 3.0342e+01, -1.8976e+01),
    3: (-28.056, -1.4988e-01, 1.8271e-01, -2.4549e+00, 9.1704e+00, -2.1198e+01, 2.6958e+01, -1.4557e+01),
    4: (27.852, -3.9007e-01, 4.3337e-01, -3.2543e+00, 1.1956e+01, -2.9063e+01, 4.3445e+01, -2.5698e+01),
    5: (-104.03, -2.213e-01, 2.9877e-01, -8.2603e-01, 1.689e+00, -2.6098e+00, 2.6008e+00, -1.0074e+00),
    6: (12.675, 4.4841e-02, -1.0559e-01, 5.1989e-01, -1.067e+00, 1.1297e+00, -5.8503e-01, 1.1444e-01),
    7: (-4.022, -4.249e-01, 1.0083e+00, -1.9183e+00, 2.4925e+00, -1.7054e+00, 5.6881e-01, -7.4331e-02),
    8: (-106.77, -1.648e-01, -1.2214e-02, 9.4858e-02, -5.5035e-02, 1.5801e-02, -2.5123e-03, 1.4274e-04),
    9: (-4.9594, -1.7531e-01, 1.2556e-01, -7.4367e-02, 3.0343e-02, -7.8928e-03, 1.1667e-03, -7.5298e-05),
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
