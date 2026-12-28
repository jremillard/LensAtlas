"""US9417432B2/example-3: miniature camera lens, 5 elements, 4.606 mm, f/2.22. RayOptics 0.9.12.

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
EPD = 4.606 / 2.22
HALF_FIELD = 40.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.28, None),  # 1: stop
    (2.0, 0.719, (1.5438, 55.57)),
    (-20.333, 0.03, None),
    (7.719, 0.2, (1.6349, 23.97)),
    (2.297, 0.438, None),  # 5
    (14.026, 0.669, (1.5348, 55.66)),
    (40.452, 0.516, None),
    (-8.157, 0.658, (1.5348, 55.66)),
    (-1.411, 0.44, None),
    (-15.646, 0.562, (1.5348, 55.66)),  # 10
    (1.587, 0.347, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.856, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.2653, 1.927e-03, -2.047e-02, 2.727e-02, -2.654e-02, 1.267e-02, -4.978e-03),
    3: (0.0, -1.145e-01, 4.459e-01, -6.947e-01, 5.145e-01, -2.036e-01, 3.597e-02),
    4: (0.0, -2.377e-01, 7.254e-01, -1.067e+00, 8.224e-01, -3.439e-01, 6.574e-02),
    5: (-7.552, -7.47e-02, 3.013e-01, -3.709e-01, 2.513e-01, -8.485e-02, 1.219e-02),
    6: (0.0, -7.855e-02, 2.115e-02, -7.147e-03, -4.862e-04, 3.973e-03, 0.0),
    7: (0.0, -4.71e-02, -1.628e-02, 1.047e-02, -6.98e-03, 2.503e-03, 0.0),
    8: (0.0, 1.909e-02, -3.598e-03, -3.623e-03, 8.643e-04, -5.326e-05, 0.0),
    9: (-1.922, 6.986e-02, -4.374e-02, 2.791e-02, -8.935e-03, 1.336e-03, -7.7e-05),
    10: (0.0, -4.433e-02, -1.543e-03, 4.874e-03, -1.083e-03, 9.915e-05, -3.407e-06),
    11: (-6.754, -4.224e-02, 1.007e-02, -1.862e-03, 2.158e-04, -1.458e-05, 4.347e-07),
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
