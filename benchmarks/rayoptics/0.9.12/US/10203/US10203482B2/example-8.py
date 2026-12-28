"""US10203482B2/example-8: miniature camera lens, 6 elements, 3.89 mm, f/2.24. RayOptics 0.9.12.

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
EPD = 3.89 / 2.24
HALF_FIELD = 38.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.266, None),  # 1: stop
    (1.426, 0.587, (1.5443, 55.86)),
    (5.934, 0.036, None),
    (7.067, 0.223, (1.6391, 23.25)),
    (3.009, 0.273, None),  # 5
    (5.729, 0.354, (1.5348, 55.66)),
    (8.689, 0.282, None),
    (16.553, 0.32, (1.6391, 23.25)),
    (10.022, 0.263, None),
    (18.021, 0.505, (1.5348, 55.66)),  # 10
    (-1.336, 0.055, None),
    (-9.729, 0.508, (1.5348, 55.66)),
    (1.099, 0.3, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.585, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.9949, 3.632e-02, 4.791e-02, -1.651e-01, 2.595e-01, -1.832e-01, 0.0, 0.0),
    3: (0.0, -3.296e-01, 7.065e-01, -8.135e-01, 2.98e-01, 0.0, 0.0, 0.0),
    4: (0.0, -3.707e-01, 9.815e-01, -1.067e+00, 3.925e-01, 5.971e-02, 0.0, 0.0),
    5: (-14.24, -5.621e-02, 4.59e-01, -4.713e-01, 2.565e-01, 2.688e-02, 0.0, 0.0),
    6: (0.0, -1.637e-01, 1.183e-01, -1.748e-01, 1.731e-01, -3.747e-05, 0.0, 0.0),
    7: (0.0, -9.995e-02, -1.041e-01, 2.3e-01, -2.959e-01, 1.764e-01, 0.0, 0.0),
    8: (0.0, -7.894e-02, -1.053e-01, 3.001e-01, -4.832e-01, 3.357e-01, -8.881e-02, 0.0),
    9: (0.0, -1.144e-01, -1.465e-02, 1.013e-01, -1.381e-01, 9.738e-02, -3.325e-02, 4.218e-03),
    10: (0.0, 5.526e-02, -8.701e-02, 3.153e-04, 5.016e-03, 8.967e-05, 0.0, 0.0),
    11: (-9.015, 1.327e-01, -5.089e-02, -4.242e-02, 3.217e-02, -7.607e-03, 5.869e-04, 5.27e-06),
    12: (0.0, -1.128e-01, 2.299e-02, 1.862e-02, -9.583e-03, 1.708e-03, -1.103e-04, -9.641e-08),
    13: (-8.353, -1.186e-01, 6.874e-02, -3.235e-02, 1.007e-02, -1.93e-03, 2.029e-04, -8.825e-06),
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
