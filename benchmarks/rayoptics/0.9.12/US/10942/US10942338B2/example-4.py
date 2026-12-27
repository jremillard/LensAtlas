"""US10942338B2/example-4: wide-angle lens, 5 elements, 1.88 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.88 / 2.3
HALF_FIELD = 55.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50000.0, 0.2555, (1.535, 55.66)),  # 1
    (4.6208, 0.4811, None),
    (0.0, 0.0628, None),  # 3: stop
    (0.0, 0.6118, (1.544, 55.86)),
    (-1.2083, 0.0601, None),  # 5
    (3.4176, 0.2358, (1.661, 20.37)),
    (1.9098, 0.2433, None),
    (-3.3031, 0.8361, (1.535, 55.66)),
    (-0.6476, 0.1588, None),
    (2.6555, 0.4123, (1.661, 20.37)),  # 10
    (0.6868, 0.2922, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.5853, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.105095e-01, -3.187898e-01, 2.378319e-01, -5.814225e-02, -6.401283e-02, 2.631158e-02, 0.0),
    2: (0.0, 5.550665e-01, 2.514082e-01, -2.793401e+00, 8.409688e+00, -1.189825e+01, 6.288743e+00, 0.0),
    4: (0.0, -1.256969e-01, -2.902973e-01, 3.398346e-01, -4.694887e+00, -1.75514e-11, 0.0, 0.0),
    5: (0.0, -2.957236e-02, -4.219707e-01, 1.964177e+00, -7.461296e+00, 1.335492e+01, -1.773782e+01, 9.567404e+00),
    6: (0.0, -2.474477e-01, -1.49028e-01, 9.4958e-01, -2.478092e+00, 2.869132e+00, -1.633924e+00, 0.0),
    7: (0.0, -2.200098e-01, 4.994203e-02, 1.06488e-03, -9.378248e-02, 2.592505e-02, -9.325692e-03, 0.0),
    8: (0.0, 2.039792e-01, -3.182333e-02, -2.125742e-02, -1.39153e-03, -2.756319e-03, 8.895767e-03, -1.483016e-03),
    9: (-2.963167, -1.339758e-01, 5.358069e-02, 3.189312e-02, 2.380943e-02, -7.877977e-04, -3.040199e-03, -2.301546e-03),
    10: (0.0, -2.204477e-01, -1.380856e-03, 8.931776e-03, -4.71327e-03, -1.93103e-03, 6.091021e-04, 3.932583e-04),
    11: (-5.21734, -1.048087e-01, 2.886538e-02, -4.442541e-03, -4.914906e-04, 1.372065e-04, 0.0, 0.0),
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
