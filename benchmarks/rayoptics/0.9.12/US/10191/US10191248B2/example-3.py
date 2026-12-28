"""US10191248B2/example-3: miniature camera lens, 7 elements, 7.04 mm, f/1.73. RayOptics 0.9.12.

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
EPD = 7.04 / 1.73
HALF_FIELD = 35.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.771, None),  # 1: stop
    (3.054, 1.031, (1.5438, 55.57)),
    (100.0, 0.03, None),
    (3.512, 0.3, (1.6349, 23.97)),
    (2.224, 0.893, None),  # 5
    (-100.0, 0.584, (1.5348, 55.66)),
    (-8.285, 0.093, None),
    (-100.0, 0.649, (1.5348, 55.66)),
    (100.0, 0.832, None),
    (-8.231, 0.611, (1.5438, 55.57)),  # 10
    (-2.927, 0.033, None),
    (-17.671, 1.206, (1.6142, 25.58)),
    (-100.0, 0.454, None),
    (100.0, 0.728, (1.5348, 55.66)),
    (2.976, 0.34, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.763, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.495e-03, -4.97e-04, 1.32e-04, -2.029e-06, 0.0, 0.0, 0.0),
    3: (0.0, 1.139e-03, 1.167e-03, -2.268e-04, 9.859e-06, 0.0, 0.0, 0.0),
    4: (0.0, -4.195e-02, 1.265e-02, -2.26e-03, 1.55e-04, 0.0, 0.0, 0.0),
    5: (0.0, -4.764e-02, 1.29e-02, -2.37e-03, 1.394e-04, 8.605e-06, 0.0, 0.0),
    6: (0.0, -2.266e-03, -2.394e-03, 1.543e-04, -7.792e-06, 0.0, 0.0, 0.0),
    7: (0.0, -1.21e-02, -1.613e-04, -1.069e-04, 6.624e-05, 0.0, 0.0, 0.0),
    8: (0.0, -2.148e-02, 9.998e-04, 2.304e-04, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.522e-02, -3.727e-04, -8.733e-05, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -6.239e-03, 3.258e-03, -9.653e-04, 6.283e-05, 0.0, 0.0, 0.0),
    11: (-1.967, 4.188e-03, 1.782e-03, -5.684e-04, 4.266e-05, 0.0, 0.0, 0.0),
    12: (0.0, 3.461e-03, 7.29e-05, -1.059e-03, 3.034e-04, -4.064e-05, 2.044e-06, 0.0),
    13: (0.0, 6.455e-03, -4.205e-03, 8.86e-04, -1.14e-04, 8.812e-06, -3.821e-07, 7.291e-09),
    14: (0.0, -2.567e-02, 9.424e-04, 3.86e-04, -5.207e-05, 2.691e-06, -5.753e-08, 3.131e-10),
    15: (-6.154, -1.942e-02, 2.521e-03, -2.351e-04, 1.41e-05, -4.65e-07, 6.292e-09, 0.0),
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
