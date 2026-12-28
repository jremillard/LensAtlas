"""US11994747B2/example-5: miniature camera lens, 9 elements, 5.8 mm, f/2. RayOptics 0.9.12.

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
EPD = 5.8 / 2
HALF_FIELD = 39.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.376, 0.894, (1.5443, 55.9)),  # 1: stop
    (21.072, 0.026, None),
    (4.648, 0.24, (1.6707, 19.2)),
    (3.009, 0.331, None),
    (-20.724, 0.285, (1.6707, 19.2)),  # 5
    (-30.033, 0.204, None),
    (23.284, 0.396, (1.5443, 55.9)),
    (-39.42, 0.052, None),
    (186.291, 0.305, (1.5443, 55.9)),
    (-77.21, 0.208, None),  # 10
    (-29.267, 0.609, (1.5443, 55.9)),
    (-63.526, 0.313, None),
    (-2.869, 0.272, (1.6707, 19.2)),
    (-3.11, 0.03, None),
    (4.211, 0.762, (1.5443, 55.9)),  # 15
    (17.25, 0.605, None),
    (-29.143, 0.621, (1.5443, 55.9)),
    (2.887, 0.25, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.501, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.2139, 1.896e-03, 1.345e-03, -2.231e-03, 2.217e-03, -1.29e-03, 3.957e-04, -5.205e-05),
    2: (0.0, -3.838e-02, 5.77e-02, -5.943e-02, 4.365e-02, -2.067e-02, 5.478e-03, -6.131e-04),
    3: (-9.577, -4.008e-02, 2.67e-02, -1.465e-02, 8.83e-03, -4.478e-03, 1.299e-03, -1.385e-04),
    4: (-8.286, 2.022e-02, -3.621e-02, 3.826e-02, -3.147e-02, 1.652e-02, -4.867e-03, 6.55e-04),
    5: (0.0, 1.971e-02, -8.833e-03, -3.708e-03, 2.848e-03, 5.628e-03, -3.985e-03, 6.434e-04),
    6: (0.0, 1.015e-02, -4.151e-03, 4.021e-03, -6.698e-03, 1.217e-02, -4.743e-03, 2.927e-04),
    7: (0.0, -5e-02, 2.974e-02, -5.079e-02, 3.738e-02, -1.662e-02, 6.468e-03, -1.44e-03),
    8: (0.0, -1.886e-02, -2.164e-02, -1.675e-02, 1.258e-02, 1.292e-04, -1.462e-03, 1.198e-04),
    9: (0.0, 3.862e-02, -7.587e-02, 2.352e-02, -1.397e-03, 3.078e-04, -5.621e-04, -1.958e-05),
    10: (0.0, 1.881e-02, -4.837e-02, 8.386e-03, 1.072e-03, 2.336e-04, -5.757e-04, 1.583e-04),
    11: (0.0, -3.641e-02, 4.784e-03, -1.351e-02, 2.128e-04, 1.341e-03, 3.787e-04, -1.376e-04),
    12: (0.0, -9.316e-02, 4.231e-02, -1.185e-02, -5.963e-04, 1.415e-03, -3.492e-04, 2.898e-05),
    13: (0.04494, -5.364e-02, 3.344e-02, -9.758e-03, 2.784e-03, -5.116e-04, 4.862e-05, -2.274e-06),
    14: (-1.667, -1.719e-02, 2.771e-03, -2.257e-03, 1.792e-03, -3.56e-04, 1.894e-05, 3.067e-07),
    15: (0.0, -1.39e-02, -1.132e-02, 3.617e-03, -7.342e-04, 5.954e-05, 4.973e-06, -7.76e-07),
    16: (0.0, 1.01e-02, -4.36e-03, 2.456e-04, 7.851e-05, -1.493e-05, 9.982e-07, -2.467e-08),
    17: (0.0, -6.385e-02, 1.75e-02, -1.97e-03, 8.474e-05, 1.576e-06, -2.445e-07, 5.531e-09),
    18: (-9.09, -3.632e-02, 9.946e-03, -1.861e-03, 2.168e-04, -1.524e-05, 5.901e-07, -9.552e-09),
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
