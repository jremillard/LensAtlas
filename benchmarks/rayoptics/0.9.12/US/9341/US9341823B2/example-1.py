"""US9341823B2/example-1: miniature camera lens, 5 elements, 2.917 mm, f/2.45. RayOptics 0.9.12.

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
EPD = 2.917 / 2.45
HALF_FIELD = 37.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.17, None),  # 1: stop
    (1.022, 0.441, (1.544, 55.57)),
    (-13.146, 0.048, None),
    (-4.287, 0.234, (1.639, 23.25)),
    (4.858, 0.284, None),  # 5
    (42.666, 0.267, (1.535, 55.66)),
    (18.737, 0.276, None),
    (-2.087, 0.301, (1.639, 23.25)),
    (-2.715, 0.06, None),
    (1.125, 0.512, (1.535, 55.66)),  # 10
    (0.916, 0.4, None),
    (0.0, 0.175, (1.517, 64.17)),
    (0.0, 0.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.06114, -6.219e-02, 2.299e-01, -1.989e+00, 3.816e+00, -4.291e+00, -4.029e+00, 0.0),
    3: (-41.01, -7.195e-04, -1.983e+00, 1.225e+01, -4.177e+01, 6.014e+01, -2.701e+01, 0.0),
    4: (-130.0, 1.036e-01, -1.063e+00, 1.113e+01, -4.128e+01, 6.352e+01, -2.433e+01, 0.0),
    5: (44.89, 2.32e-01, 7.439e-01, -2.971e+00, 1.313e+01, -3.13e+01, 3.607e+01, 0.0),
    6: (-0.1315, -3.038e-01, 5.806e-02, -1.054e+01, 7.809e+01, -2.544e+02, 4.009e+02, -2.542e+02),
    7: (-0.2006, 2.222e-01, -2.504e+00, 3.378e+00, 5.73e+00, -2.508e+01, 3.159e+01, -1.403e+01),
    8: (-19.73, 1.42e+00, -5.214e+00, 1.055e+01, -1.626e+01, 1.668e+01, -1.016e+01, 2.658e+00),
    9: (1.298, 8.958e-01, -2.087e+00, 2.367e+00, -1.743e+00, 7.859e-01, -1.805e-01, 1.389e-02),
    10: (-3.587, -6.795e-01, 4.538e-01, -1.844e-01, 9.445e-02, -4.499e-02, 1.159e-02, -1.158e-03),
    11: (-5.022, -3.469e-01, 2.757e-01, -2e-01, 1.111e-01, -4.075e-02, 8.258e-03, -6.788e-04),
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
