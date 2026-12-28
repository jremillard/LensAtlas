"""US9354427B2/example-1: miniature camera lens, 6 elements, 3.03 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.03 / 2.2
HALF_FIELD = 37.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.155, None),  # 1: stop
    (1.3421, 0.428, (1.544, 55.57)),
    (27.1744, 0.058, None),
    (7.87, 0.19, (1.635, 23.91)),
    (1.8165, 0.171, None),  # 5
    (1.8016, 0.231, (1.535, 56.16)),
    (2.6007, 0.425, None),
    (-1.9249, 0.477, (1.544, 55.57)),
    (-0.6143, 0.017, None),
    (2.7974, 0.285, (1.535, 56.16)),  # 10
    (0.7122, 0.258, None),
    (-3.4643, 0.195, (1.535, 56.16)),
    (-89.9982, 0.15, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.631, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.4059, -5.184e-02, 6.259e-02, -5.653e-01, 6.498e-01, 9.296e-01, -2.958e+00),
    3: (0.0, -3.08e-01, 1.952e+00, -7.994e+00, 1.798e+01, -2.561e+01, 1.557e+01),
    4: (0.0, -5.306e-01, 3.57e+00, -1.227e+01, 2.451e+01, -3.265e+01, 2.091e+01),
    5: (-19.01, -1.049e-01, 1.608e+00, -4.242e+00, 6.137e+00, -6.943e+00, 4.411e+00),
    6: (0.0, -4.49e-01, 4.557e-01, -5.831e-01, 1.13e+00, -8.414e-01, 0.0),
    7: (0.0, -1.814e-01, 1.438e-02, -2.13e-01, 4.676e-01, 0.0, 0.0),
    8: (0.0, 8.579e-02, 4.806e-02, -7.654e-02, -1.554e-01, 1.153e-01, 0.0),
    9: (-4.452, -2.844e-01, 3.402e-01, -1.496e-01, 1.02e-01, -6.663e-02, 7.988e-03),
    10: (0.0, -3.134e-01, 5.972e-02, 1.988e-02, -1.261e-02, 3.362e-03, -3.499e-04),
    11: (-8.959, -2.23e-01, 1.048e-01, -4.726e-02, 1.489e-02, -2.397e-03, 6.854e-05),
    12: (0.0, 4.489e-02, -2.651e-03, -4.166e-05, -3.777e-05, 0.0, 0.0),
    13: (0.0, -6.882e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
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
