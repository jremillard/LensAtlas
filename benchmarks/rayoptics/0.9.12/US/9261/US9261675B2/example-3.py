"""US9261675B2/example-3: miniature camera lens, 5 elements, 3.785 mm, f/2.27. RayOptics 0.9.12.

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
EPD = 3.785 / 2.27
HALF_FIELD = 37.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.18, None),  # 1: stop
    (1.546, 0.5, (1.544, 55.57)),
    (-8.815, 0.069, None),
    (-5.036, 0.238, (1.639, 23.25)),
    (5.498, 0.322, None),  # 5
    (3.82, 0.25, (1.639, 23.25)),
    (4.272, 0.459, None),
    (-1.65, 0.494, (1.535, 55.66)),
    (-0.833, 0.377, None),
    (-11.572, 0.388, (1.535, 55.66)),  # 10
    (1.463, 0.3, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.832, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.1097, -3.978e-02, 5.5e-02, -3.079e-01, 4.082e-01, -3.53e-01, 5.217e-02),
    3: (0.0, -1.14e-01, 5.69e-01, -1.882e+00, 3.563e+00, -3.839e+00, 1.659e+00),
    4: (0.0, -6.813e-02, 9.081e-01, -2.7e+00, 5.028e+00, -5.225e+00, 2.233e+00),
    5: (6.865, -1.058e-01, 5.3e-01, -1.431e+00, 2.432e+00, -2.548e+00, 1.019e+00),
    6: (0.0, -3.783e-01, 1.508e-01, -8.083e-01, 1.409e+00, -1.258e+00, 4.887e-01),
    7: (0.0, -2.394e-01, 3.933e-02, -1.532e-01, 1.601e-01, 1.417e-02, 1.849e-02),
    8: (0.0, -4.85e-03, 1.953e-01, -1.043e-01, -1.341e-01, 2.079e-01, -7.832e-02),
    9: (-2.361, -9.381e-02, 8.733e-02, 7.019e-03, 1.961e-02, -2.631e-02, 5.495e-03),
    10: (0.0, -2.326e-02, -1.761e-02, 1.005e-02, -2.561e-03, 4.04e-04, -2.949e-05),
    11: (-9.961, -7.818e-02, 2.868e-02, -1.038e-02, 2.205e-03, -2.542e-04, 1.007e-05),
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
