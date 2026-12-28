"""US10191248B2/example-7: miniature camera lens, 7 elements, 7.04 mm, f/1.83. RayOptics 0.9.12.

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
EPD = 7.04 / 1.83
HALF_FIELD = 35.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.734, None),  # 1: stop
    (3.085, 1.19, (1.5438, 55.57)),
    (11.759, 0.179, None),
    (3.692, 0.26, (1.6391, 23.25)),
    (2.891, 0.468, None),  # 5
    (26.089, 0.756, (1.5348, 55.66)),
    (-5.068, 0.252, None),
    (-3.383, 1.086, (1.6391, 23.25)),
    (-6.318, 0.242, None),
    (-4.06, 0.638, (1.5348, 55.66)),  # 10
    (-4.56, 0.03, None),
    (4.809, 0.916, (1.5348, 55.66)),
    (16.148, 0.975, None),
    (100.0, 0.883, (1.5348, 55.66)),
    (3.323, 0.4, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.595, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 4.044e-03, -3.141e-03, 3.392e-03, -1.779e-03, 5.41e-04, -8.553e-05, 5.707e-06),
    3: (-14.45, -4.974e-03, -1.244e-03, 8.003e-03, -6.553e-03, 2.649e-03, -5.469e-04, 4.528e-05),
    4: (-8.301, -3.535e-02, 2.668e-03, 1.04e-02, -1.003e-02, 4.498e-03, -1.043e-03, 9.707e-05),
    5: (-6.359, -2.547e-02, 4.308e-03, -5.864e-04, -1.689e-04, 7.675e-05, -2.165e-05, 2.37e-06),
    6: (0.0, -1.474e-02, 3.464e-03, -7.038e-03, 4.593e-03, -1.819e-03, 4.294e-04, -4.494e-05),
    7: (3.978, -7.569e-03, -1.31e-03, -1.548e-03, 1.087e-03, -2.984e-04, 4.269e-05, -2.475e-06),
    8: (-5.383, -2.332e-02, 7.453e-04, -1.404e-03, 8.168e-04, -2.744e-04, 4.76e-05, -2.467e-06),
    9: (0.0, -5.307e-03, 3.277e-04, -6.69e-05, -2.278e-06, 3.451e-06, 6.729e-07, 0.0),
    10: (0.0, 6.152e-03, 1.575e-04, 2.602e-05, 9.558e-07, 9.317e-07, 3.936e-07, -7.412e-08),
    11: (-1.606, -1.201e-02, 2.232e-03, 3.14e-04, -1.011e-04, 8.609e-06, 1.316e-07, -4.845e-08),
    12: (-16.59, 1.017e-02, -9.959e-03, 2.712e-03, -4.412e-04, 3.639e-05, -1.248e-06, 7.864e-09),
    13: (0.0, 2.185e-02, -1.282e-02, 2.998e-03, -4.338e-04, 3.706e-05, -1.702e-06, 3.236e-08),
    14: (0.0, -2.464e-02, 1.071e-03, 2.646e-04, -3.718e-05, 1.93e-06, -3.74e-08, 0.0),
    15: (-0.6122, -3.437e-02, 4.544e-03, -5.099e-04, 4.068e-05, -2.029e-06, 5.488e-08, -6.111e-10),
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
