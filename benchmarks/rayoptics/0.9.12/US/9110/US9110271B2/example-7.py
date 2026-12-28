"""US9110271B2/example-7: miniature camera lens, 7 elements, 3.452 mm, f/2.01. RayOptics 0.9.12.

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
EPD = 3.452 / 2.01
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (2.409, 0.531, (1.5438, 55.57)),
    (-7.584, 0.02, None),
    (3.487, 0.29, (1.6349, 23.97)),
    (1.921, 0.36, None),  # 5
    (-21.075, 0.509, (1.5346, 56.16)),
    (-3.212, 0.025, None),
    (-9.795, 0.3, (1.6349, 23.97)),
    (47.382, 0.204, None),
    (-1.594, 0.554, (1.5346, 56.16)),  # 10
    (-0.855, 0.026, None),
    (3.668, 0.317, (1.6349, 23.97)),
    (2.395, 0.131, None),
    (2.8544, 0.43, (1.5346, 56.16)),
    (1.0356, 0.4, None),  # 15
    (0.0, 0.21, (1.564, 51.3)),
    (0.0, 0.589, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -6.534e-04, -2.111e-02, 3.737e-02, -5.338e-02, 0.0, 0.0, 0.0),
    3: (0.0, -1.764e-03, 6.379e-02, -1.818e-01, 5.655e-02, 0.0, 0.0, 0.0),
    4: (0.0, -1.274e-01, 1.52e-01, -2.428e-01, 6.957e-02, 0.0, 0.0, 0.0),
    5: (0.0, -1.846e-01, 1.112e-01, -1.432e-01, 2.448e-02, 0.0, 0.0, 0.0),
    6: (0.0, -5.965e-02, -8.22e-02, 1.301e-02, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -8.331e-02, -4.934e-02, 1.734e-02, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.701e-01, 2.576e-02, -7.037e-03, 2.402e-03, 0.0, 0.0, 0.0),
    9: (0.0, -1.195e-01, 4.895e-02, -3.118e-02, 1.489e-02, 0.0, 0.0, 0.0),
    10: (0.0, 8.022e-02, 5.987e-02, -4.834e-03, -3.066e-03, 0.0, 0.0, 0.0),
    11: (-2.79, -9.767e-02, 8.116e-02, 1.606e-02, -9.396e-03, -2.518e-03, 8.407e-04, 0.0),
    12: (0.0, -4.089e-02, -1.783e-02, 4.733e-03, -1.866e-03, 3.97e-04, 0.0, 0.0),
    13: (0.0, -7.313e-02, -6.54e-03, 1.498e-03, -2.527e-05, 6.254e-05, -1.195e-05, 0.0),
    14: (0.0, -1.26e-01, 2.021e-02, 1.023e-03, -5.93e-04, 3.388e-05, 3.746e-06, -3.57e-07),
    15: (-5.955, -7.527e-02, 2.177e-02, -3.616e-03, 2.765e-04, -1.611e-05, 1.267e-06, 0.0),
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
