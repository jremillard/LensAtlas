"""US9291798B2/example-2: miniature camera lens, 6 elements, 6.764 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 6.764 / 2.4
HALF_FIELD = 41.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.185, None),  # 1: stop
    (4.053, 1.066, (1.5438, 55.57)),
    (-8.816, 0.101, None),
    (35.089, 0.5, (1.6142, 25.58)),
    (4.155, 0.648, None),  # 5
    (8.544, 0.71, (1.5346, 56.16)),
    (29.084, 0.609, None),
    (-4.038, 1.305, (1.5346, 56.16)),
    (-2.016, 0.053, None),
    (11.903, 0.79, (1.6142, 25.58)),  # 10
    (5.003, 0.606, None),
    (6.366, 1.097, (1.5346, 56.16)),
    (2.525, 0.6, None),
    (0.0, 0.3, (1.567, 37.8)),
    (0.0, 0.85, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.806e-03, -1.408e-03, 1.483e-04, -2.127e-04, 0.0, 0.0, 0.0),
    3: (0.0, 1.014e-02, -6.129e-03, -8.568e-04, 2.706e-04, 0.0, 0.0, 0.0),
    4: (0.0, 3.547e-03, 6.567e-04, -2.831e-03, 6.58e-04, 0.0, 0.0, 0.0),
    5: (0.0, -1.407e-02, 7.185e-03, -2.432e-03, 3.266e-04, 0.0, 0.0, 0.0),
    6: (0.0, -1.733e-02, 7.447e-04, -4.76e-04, 1.354e-04, 0.0, 0.0, 0.0),
    7: (0.0, -8.408e-03, -5.976e-04, -1.198e-04, 6.402e-05, 0.0, 0.0, 0.0),
    8: (0.0, 2.757e-04, 2.427e-03, -2.805e-05, -1.424e-05, 0.0, 0.0, 0.0),
    9: (-2.706, -1.128e-02, 1.653e-03, 1.199e-04, -1.105e-05, -5.852e-07, 2.008e-08, 0.0),
    10: (0.0, 1.201e-04, -6.291e-04, 2.665e-05, -3.859e-06, 1.975e-07, 0.0, 0.0),
    11: (0.0, -6.202e-03, -1.038e-04, 2.933e-06, -1.143e-07, 1.777e-08, -6.163e-10, 0.0),
    12: (0.0, -1.439e-02, 5.183e-04, 7.56e-06, -8.6e-07, 1.326e-08, 1.495e-10, -3.814e-12),
    13: (-5.182, -8.058e-03, 4.112e-04, -1.829e-05, 4.749e-07, -6.914e-09, 7.295e-11, 0.0),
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
