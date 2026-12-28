"""US11561378B2/example-5: miniature camera lens, 9 elements, 5.62 mm, f/2. RayOptics 0.9.12.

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
EPD = 5.62 / 2
HALF_FIELD = 39.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.528, 0.665, (1.5443, 55.9)),  # 1: stop
    (19.98, 0.072, None),
    (5.371, 0.323, (1.6707, 19.2)),
    (3.254, 0.469, None),
    (-77.332, 0.246, (1.5443, 55.9)),  # 5
    (-24.824, 0.095, None),
    (-97.181, 0.321, (1.5443, 55.9)),
    (-34.642, 0.045, None),
    (-63.761, 0.292, (1.5443, 55.9)),
    (52.8, 0.306, None),  # 10
    (13.401, 0.554, (1.5443, 55.9)),
    (-17.886, 0.354, None),
    (-3.237, 0.316, (1.6707, 19.2)),
    (-2.893, 0.03, None),
    (5.363, 0.601, (1.5443, 55.9)),  # 15
    (12.613, 0.57, None),
    (-83.897, 0.6, (1.5443, 55.9)),
    (2.532, 0.25, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.695, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.2824, 8.742e-05, -2.22e-04, 7.294e-04, -6.36e-04, 2.431e-04, -4.372e-06, -1.69e-05),
    2: (0.0, -1.786e-02, 2.214e-02, -1.385e-02, 4.869e-03, -7.111e-04, -4.637e-05, 1.137e-05),
    3: (-19.92, -2.365e-02, 2.415e-02, -1.356e-02, 4.928e-03, -7.753e-04, 1.287e-04, -3.491e-05),
    4: (-12.42, 2.203e-02, -1.379e-02, 1.245e-02, -5.473e-03, 1.695e-03, -2.851e-04, 2.011e-04),
    5: (0.0, -1.218e-02, -9.821e-03, -4.108e-04, -3.369e-04, 2.288e-04, 2.228e-04, 1.291e-05),
    6: (0.0, -6.273e-03, -1.042e-02, -9.206e-04, 3.279e-04, 1.692e-04, 6.659e-05, -2.902e-05),
    7: (0.0, -1.244e-02, -9.295e-03, -2.477e-04, -4.349e-04, 9.79e-05, 1.54e-04, 1.116e-05),
    8: (0.0, -6.064e-03, -1.13e-02, -1.141e-03, 3.635e-04, 2.092e-04, 6.357e-05, -5.938e-05),
    9: (0.0, -1.824e-02, -3.106e-03, 1.546e-03, 1.031e-04, 1.632e-04, 1.474e-05, -4.076e-05),
    10: (0.0, -4.479e-02, 4.468e-04, 1.074e-03, 4.161e-04, 6.566e-05, -2.909e-05, 8.274e-06),
    11: (0.0, -3.644e-02, 7.678e-05, -2.609e-03, -5.616e-05, 2.973e-04, 5.83e-05, -1.87e-05),
    12: (0.0, -5.14e-02, 1.069e-02, -2.252e-03, -1.306e-03, 1.134e-03, -2.692e-04, 2.192e-05),
    13: (0.7454, -1.881e-02, 2.193e-02, -1.22e-02, 4.184e-03, -6.775e-04, 2.736e-05, 2.134e-06),
    14: (-5.47, -2.135e-02, 1.639e-02, -8.535e-03, 2.327e-03, -3.048e-04, 1.725e-05, -4.044e-07),
    15: (0.0, -1.501e-02, -8.166e-04, -1.211e-03, 3.374e-04, -5.781e-05, 5.423e-06, -1.809e-07),
    16: (0.0, -3.621e-03, -5.245e-04, -6.036e-04, 1.163e-04, -7.958e-06, -2.238e-08, 2.47e-08),
    17: (0.0, -6.988e-02, 1.536e-02, -1.778e-03, 1.444e-04, -8.506e-06, 3.13e-07, -5.12e-09),
    18: (-5.78, -4.497e-02, 1.162e-02, -2.096e-03, 2.376e-04, -1.595e-05, 5.772e-07, -8.663e-09),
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
