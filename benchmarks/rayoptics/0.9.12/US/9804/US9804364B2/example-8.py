"""US9804364B2/example-8: miniature camera lens, 6 elements, 6.492 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 6.492 / 2.3
HALF_FIELD = 42.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-121.481, 1.498, (1.5438, 55.57)),  # 1
    (-10.738, 0.05, None),
    (0.0, 0.02, None),  # 3: stop
    (5.787, 1.069, (1.5438, 55.57)),
    (-6.075, 0.071, None),  # 5
    (7.376, 0.5, (1.6349, 23.97)),
    (2.795, 0.822, None),
    (23.065, 0.624, (1.6349, 23.97)),
    (12.062, 0.457, None),
    (-9.734, 1.374, (1.5346, 56.16)),  # 10
    (-1.915, 0.614, None),
    (656.055, 0.98, (1.5346, 56.16)),
    (2.145, 1.0, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.525, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.512e-03, 4.993e-04, -1.992e-05, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 3.944e-03, -1.77e-04, 1.572e-04, 0.0, 0.0, 0.0, 0.0),
    4: (-0.4119, 6.709e-03, -1.463e-03, 2.364e-04, -8.65e-05, 0.0, 0.0, 0.0),
    5: (7.182, 1.294e-02, -7.818e-03, 2.106e-03, -2.137e-04, 0.0, 0.0, 0.0),
    6: (0.0, -9.917e-03, -3.025e-04, -1.057e-03, 5.066e-04, -5.669e-05, 0.0, 0.0),
    7: (-3.898, -3.701e-03, 5.578e-03, -2.371e-03, 5.268e-04, -4.496e-05, 0.0, 0.0),
    8: (0.0, -1.94e-02, 8.988e-04, 8.515e-04, -1.447e-04, 4.245e-06, 0.0, 0.0),
    9: (0.0, -1.611e-02, 1.714e-04, 2.262e-04, -9.236e-06, -1.041e-06, 0.0, 0.0),
    10: (0.0, 1.342e-03, -1.961e-04, -2.509e-04, 6.816e-05, -5.172e-06, 0.0, 0.0),
    11: (-3.306, -1.329e-02, 3.189e-03, -5.55e-04, 8.673e-05, -5.194e-06, -1.005e-07, 1.288e-08),
    12: (0.0, -1.186e-02, 8.617e-04, -1.559e-05, 6.579e-08, -3.94e-08, 2.195e-09, -3.268e-11),
    13: (-5.672, -9.221e-03, 9.387e-04, -7.46e-05, 3.53e-06, -9.134e-08, 9.866e-10, 0.0),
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
