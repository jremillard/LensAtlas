"""US10203482B2/example-5: miniature camera lens, 6 elements, 3.83 mm, f/2.15. RayOptics 0.9.12.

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
EPD = 3.83 / 2.15
HALF_FIELD = 39.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.257, None),  # 1: stop
    (1.47, 0.573, (1.5443, 55.86)),
    (5.162, 0.021, None),
    (5.042, 0.223, (1.6391, 23.25)),
    (2.593, 0.245, None),  # 5
    (3.75, 0.361, (1.5348, 55.66)),
    (5.16, 0.252, None),
    (4.525, 0.32, (1.6391, 23.25)),
    (3.397, 0.31, None),
    (15.298, 0.527, (1.5348, 55.66)),  # 10
    (-1.303, 0.101, None),
    (-13.47, 0.508, (1.5348, 55.66)),
    (1.108, 0.3, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.549, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.078, 3.168e-02, 4.98e-02, -1.736e-01, 2.593e-01, -1.941e-01, 1.686e-02, 0.0),
    3: (0.332, -3.84e-01, 4.008e-01, 1.821e+00, -6.565e+00, 8.564e+00, -5.202e+00, 1.22e+00),
    4: (-8.751, -4.028e-01, 5.842e-01, 1.888e+00, -7.513e+00, 1.062e+01, -7.009e+00, 1.818e+00),
    5: (-30.71, 8.816e-02, -4.61e-02, 6.821e-01, -1.707e+00, 1.968e+00, -8.38e-01, 4.273e-02),
    6: (0.0, -1.367e-01, 2.134e-01, -1.19e+00, 3.493e+00, -5.729e+00, 4.823e+00, -1.539e+00),
    7: (0.0, -1.311e-01, 1.223e-01, -2.058e-01, -1.454e-01, 7.387e-01, -8.386e-01, 3.527e-01),
    8: (0.0, -2.588e-01, 2.378e-01, -1.892e-01, 3.666e-02, 3.159e-02, -2.498e-02, 0.0),
    9: (0.0, -2.643e-01, 2.097e-01, -1.82e-01, 1.247e-01, -3.977e-02, 9.051e-05, 1.596e-03),
    10: (0.0, 7.689e-02, -4.853e-02, -2.715e-02, 1.353e-02, -2.325e-03, 5.748e-04, -7.488e-05),
    11: (-8.035, 1.087e-01, 6.958e-02, -1.569e-01, 9.217e-02, -2.788e-02, 4.564e-03, -3.209e-04),
    12: (0.0, -9.204e-02, -2.832e-02, 4.708e-02, -1.656e-02, 2.504e-03, -1.433e-04, -1.054e-07),
    13: (-7.692, -1.091e-01, 4.746e-02, -1.72e-02, 3.834e-03, -4.601e-04, 2.27e-05, 0.0),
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
