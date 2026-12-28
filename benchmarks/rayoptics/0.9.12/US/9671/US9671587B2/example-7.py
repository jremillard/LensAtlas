"""US9671587B2/example-7: miniature camera lens, 4 elements, 3.04 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.04 / 2.2
HALF_FIELD = 37.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.147, None),  # 1: stop
    (1.376, 0.642, (1.544, 55.57)),
    (-6.877, 0.015, None),
    (20.78, 0.19, (1.635, 23.91)),
    (2.356, 0.545, None),  # 5
    (-2.016, 0.766, (1.544, 55.57)),
    (-0.61, 0.064, None),
    (2.923, 0.27, (1.535, 56.16)),
    (0.561, 0.238, None),
    (0.0, 0.2, (1.535, 56.16)),  # 10
    (0.0, 0.21, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.501, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0454, -5.104e-02, 1.173e-01, -3.819e-01, 9.045e-03, 7.462e-01, -1.145e+00, 4.398e-11),
    3: (19.43, -2.582e-01, 9.504e-01, -3.813e+00, 6.848e+00, -6.288e+00, 2.367e+00, 2.078e-05),
    4: (0.0, -1.939e-01, 1.031e+00, -4.297e+00, 8.155e+00, -7.332e+00, 2.903e+00, 0.0),
    5: (5.091, 4.344e-02, 9.404e-02, -7.332e-01, 1.596e+00, -1.432e+00, 6.301e-01, 0.0),
    6: (0.571, 2.973e-02, -2.615e-01, 3.604e-01, -1.984e-01, -1.182e-05, 0.0, 0.0),
    7: (-4.387, -2.214e-01, 1.126e-01, -9.494e-02, 5.552e-02, 5.303e-02, -3.201e-02, 0.0),
    8: (0.0, -2.93e-01, 7.071e-02, 1.607e-02, -9.169e-03, 1.059e-03, 0.0, 0.0),
    9: (-5.466, -1.806e-01, 8.694e-02, -4.18e-02, 1.181e-02, -1.612e-03, 6.331e-05, 0.0),
    10: (0.0, 2.284e-02, -4.013e-03, -3.028e-04, 8.434e-06, 0.0, 0.0, 0.0),
    11: (0.0, 2.862e-02, -3.626e-03, -5.976e-04, 2.217e-05, 0.0, 0.0, 0.0),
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
