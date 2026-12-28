"""US11561378B2/example-10: miniature camera lens, 9 elements, 6.22 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 6.22 / 2.2
HALF_FIELD = 36.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.288, 0.784, (1.5443, 55.9)),  # 1: stop
    (19.734, 0.017, None),
    (4.992, 0.268, (1.6707, 19.2)),
    (3.108, 0.488, None),
    (-574.669, 0.516, (1.5443, 55.9)),  # 5
    (-21.058, 0.091, None),
    (40.931, 0.308, (1.5443, 55.9)),
    (-160.079, 0.254, None),
    (-28.959, 0.777, (1.5443, 55.9)),
    (-62.709, 0.252, None),  # 10
    (-3.2, 0.25, (1.6707, 19.2)),
    (-3.466, 0.03, None),
    (-9.478, 0.318, (1.5443, 55.9)),
    (-4.65, 0.032, None),
    (19.516, 0.35, (1.5443, 55.9)),  # 15
    (14.08, 0.718, None),
    (-326.264, 0.766, (1.5443, 55.9)),
    (3.073, 0.25, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.509, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.7617, -1.117e-02, -3.1e-03, -3.298e-03, 1.153e-03, -7.086e-04, 1.133e-04, -2.825e-05),
    2: (0.0, -4.732e-02, 4.539e-02, -2.827e-02, 9.365e-03, -1.44e-03, -1.986e-04, 8.128e-05),
    3: (-3.214, -3.582e-02, 3.254e-02, -7.542e-03, -4.806e-04, 1.416e-03, -7.776e-04, 1.513e-04),
    4: (-3.351, 1.851e-02, -2.229e-02, 4.911e-02, -4.604e-02, 2.921e-02, -1.053e-02, 1.644e-03),
    5: (0.0, -7.044e-04, -4.908e-03, -2.532e-03, 9.444e-03, -4.396e-03, 1.225e-03, -4.012e-05),
    6: (0.0, 1.574e-02, -6.266e-02, 4.182e-03, 1.669e-02, -6.175e-03, -6.454e-06, 2.911e-04),
    7: (0.0, 2.514e-02, -8.054e-02, 6.674e-03, 2.243e-03, 2.323e-03, 1.185e-03, -8.064e-04),
    8: (0.0, 2.149e-03, -2.464e-02, -1.504e-02, 6.377e-03, 5.56e-03, -3.124e-03, 4.913e-04),
    9: (0.0, -1.09e-02, -2.732e-02, 3.262e-03, 3.334e-03, -6.024e-03, 3.77e-03, -8.069e-04),
    10: (0.0, 1.357e-02, -1.628e-02, 5.691e-03, -2.882e-03, 1.288e-03, -3.032e-04, 2.645e-05),
    11: (-3.141, -1.167e-02, 1.282e-02, -1.474e-03, -3.892e-04, 1.78e-04, -6.133e-05, 7.719e-06),
    12: (-7.659, -3.136e-02, 2.026e-02, -5.68e-03, 1.577e-03, -3.746e-04, 3.827e-05, -6.956e-07),
    13: (0.0, 2.264e-03, 4.503e-03, -3.788e-03, 4.54e-04, 1.7e-05, 3.824e-06, -9.779e-07),
    14: (0.0, 2.49e-02, -7.476e-03, 3.145e-04, 1.473e-04, -1.108e-05, -4.413e-07, 1.509e-08),
    15: (0.0, 2.502e-02, -1.237e-02, 1.332e-03, 3.179e-04, -1.145e-04, 1.372e-05, -6.601e-07),
    16: (0.0, 6.13e-03, -2.313e-03, -3.997e-04, 1.846e-04, -2.136e-05, 6.259e-07, 1.702e-08),
    17: (0.0, -5.661e-02, 1.374e-02, -1.512e-03, 5.397e-05, 4.96e-06, -5.278e-07, 1.271e-08),
    18: (-6.607, -3.655e-02, 9.603e-03, -1.771e-03, 2.129e-04, -1.584e-05, 6.542e-07, -1.14e-08),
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
