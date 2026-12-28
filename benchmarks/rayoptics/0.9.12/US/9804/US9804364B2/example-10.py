"""US9804364B2/example-10: miniature camera lens, 6 elements, 6.788 mm, f/2.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.788 / 2.41
HALF_FIELD = 41.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (22.99, 0.48, (1.5438, 55.57)),  # 1
    (12.703, 0.382, None),
    (3.883, 1.061, (1.5438, 55.57)),
    (-5.988, -0.098, None),
    (0.0, 0.182, None),  # 5: stop
    (6.184, 0.48, (1.6349, 23.97)),
    (2.54, 0.967, None),
    (6.865, 0.603, (1.5346, 56.16)),
    (6.751, 0.614, None),
    (-11.813, 1.404, (1.5346, 56.16)),  # 10
    (-1.934, 0.514, None),
    (200.0, 0.99, (1.5346, 56.16)),
    (2.082, 0.7, None),
    (0.0, 0.3, (1.567, 37.8)),
    (0.0, 1.035, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.551e-03, 2.643e-04, -5.843e-05, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 2.856e-04, 1.237e-04, -2.392e-05, 0.0, 0.0, 0.0, 0.0),
    3: (-2.112, 5.801e-03, -3.784e-04, -2.656e-04, 7.712e-05, 0.0, 0.0, 0.0),
    4: (2.494, 1.944e-02, -8.731e-03, 2.457e-03, -2.706e-04, 0.0, 0.0, 0.0),
    6: (0.0, -1.484e-02, 4.76e-03, -1.64e-03, 2.789e-04, 1.831e-05, 0.0, 0.0),
    7: (-5.961, 3.12e-03, 5.392e-03, -2.763e-03, 7.058e-04, -4.676e-05, 0.0, 0.0),
    8: (0.0, -1.762e-02, 6.79e-04, 6.47e-04, -1.33e-04, 8.19e-06, 0.0, 0.0),
    9: (0.0, -1.362e-02, -2.879e-04, 2.145e-04, -1.393e-05, 1.323e-07, 0.0, 0.0),
    10: (0.0, 3.006e-03, 8.973e-05, -3.493e-04, 6.337e-05, -3.514e-06, 0.0, 0.0),
    11: (-3.718, -1.242e-02, 3.382e-03, -6.125e-04, 8.603e-05, -4.785e-06, -6.993e-08, 9.925e-09),
    12: (0.0, -1.25e-02, 9.237e-04, -1.58e-05, 1.965e-08, -4.039e-08, 2.202e-09, -3.111e-11),
    13: (-5.994, -9.937e-03, 9.963e-04, -7.818e-05, 3.591e-06, -8.824e-08, 9.126e-10, 0.0),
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
