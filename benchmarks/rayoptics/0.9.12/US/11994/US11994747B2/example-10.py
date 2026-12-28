"""US11994747B2/example-10: miniature camera lens, 9 elements, 5.98 mm, f/2. RayOptics 0.9.12.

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
EPD = 5.98 / 2
HALF_FIELD = 38.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.418, 0.752, (1.5443, 55.9)),  # 1: stop
    (19.698, 0.081, None),
    (4.078, 0.24, (1.6707, 19.2)),
    (2.879, 0.31, None),
    (-44.959, 0.25, (1.6707, 19.2)),  # 5
    (275.986, 0.318, None),
    (22.632, 0.459, (1.5443, 55.9)),
    (-136.952, 0.074, None),
    (-27.854, 0.337, (1.5443, 55.9)),
    (-57.094, 0.278, None),  # 10
    (14.144, 0.451, (1.5443, 55.9)),
    (-9.81, 0.356, None),
    (-2.867, 0.288, (1.6707, 19.2)),
    (-3.116, 0.05, None),
    (5.686, 0.35, (1.5443, 55.9)),  # 15
    (5.038, 0.609, None),
    (37.394, 0.925, (1.5443, 55.9)),
    (2.782, 0.25, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.473, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.1692, -9.885e-04, -2.383e-03, 9.891e-04, -9.266e-04, -9.577e-05, 1.955e-04, -5.803e-05),
    2: (0.0, -3.003e-02, 3.738e-02, -3.047e-02, 1.609e-02, -5.313e-03, 8.738e-04, -5.852e-05),
    3: (-21.64, -3.221e-02, 3.069e-02, -8.889e-03, 4.696e-03, -1.666e-03, 4.574e-05, 5.53e-05),
    4: (-9.345, -4.38e-04, -3.804e-04, 2.041e-02, -4.171e-03, 3.848e-04, -1.169e-03, 4.521e-04),
    5: (0.0, 4.632e-02, -6.528e-03, 9.725e-03, 3.926e-03, -3.907e-03, -4.36e-04, 4.414e-04),
    6: (0.0, 5.141e-02, -6.3e-04, 4.347e-03, 2.157e-03, 1.388e-03, -3.468e-03, 9.951e-04),
    7: (0.0, -2.524e-02, -5.482e-03, 4.551e-03, -1.146e-03, 2.075e-04, 4.119e-04, -1.143e-04),
    8: (0.0, -3.744e-02, -1.162e-02, -4.595e-03, 3.567e-03, 3.278e-05, -2.869e-05, -4.915e-05),
    9: (0.0, -2.778e-02, -1.043e-02, 1.666e-03, 5.376e-05, 4.018e-04, 1.787e-04, -9.982e-05),
    10: (0.0, -4.973e-02, -3.544e-03, 3.234e-03, 1.595e-04, -2.31e-04, -3.828e-05, 2.081e-05),
    11: (0.0, -3.758e-02, -5.607e-03, -4.732e-03, 2.533e-04, 6.225e-04, 3.274e-05, -5.463e-05),
    12: (0.0, -2.913e-02, 7.776e-03, -4.37e-03, -6.348e-04, 1.119e-03, -2.943e-04, 2.354e-05),
    13: (0.687, -6.137e-02, 2.734e-02, -9.958e-03, 4.133e-03, -7.29e-04, 2.834e-05, 2.98e-06),
    14: (-1.938, -4.662e-02, 1.116e-02, -5.938e-03, 2.518e-03, -3.785e-04, 1.613e-05, 1.499e-07),
    15: (0.0, -2.107e-02, -4.638e-03, 8.48e-04, 1.078e-04, -7.181e-05, 8.673e-06, -2.519e-07),
    16: (0.0, -3.457e-02, 4.179e-03, -7.238e-04, 5.924e-05, -4.153e-06, 2.673e-07, 1.739e-09),
    17: (0.0, -8.485e-02, 1.706e-02, -1.786e-03, 1.417e-04, -8.674e-06, 3.105e-07, -4.162e-09),
    18: (-8.023, -4.193e-02, 1.124e-02, -2.065e-03, 2.358e-04, -1.585e-05, 5.737e-07, -8.598e-09),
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
