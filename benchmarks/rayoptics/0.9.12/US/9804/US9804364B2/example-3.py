"""US9804364B2/example-3: miniature camera lens, 6 elements, 6.805 mm, f/2.44. RayOptics 0.9.12.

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
EPD = 6.805 / 2.44
HALF_FIELD = 41.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-300.0, 1.5, (1.5438, 55.57)),  # 1
    (-4.578, 0.1, None),
    (0.0, 0.106, None),  # 3: stop
    (66.236, 0.866, (1.5438, 55.57)),
    (-6.072, 0.04, None),  # 5
    (9.53, 0.6, (1.6142, 25.58)),
    (3.046, 0.874, None),
    (8.116, 0.7, (1.6142, 25.58)),
    (6.3, 0.509, None),
    (-14.45, 1.624, (1.5346, 56.16)),  # 10
    (-1.955, 0.518, None),
    (-30.32, 1.12, (1.5346, 56.16)),
    (2.3, 1.3, None),
    (0.0, 0.3, (1.567, 37.8)),
    (0.0, 0.258, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -5.71e-03, 3.122e-04, 3.423e-05, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 1.722e-02, -3.538e-03, 6.446e-04, 0.0, 0.0, 0.0, 0.0),
    4: (99.0, 1.307e-02, -5.675e-03, 8.075e-04, -9.706e-05, 0.0, 0.0, 0.0),
    5: (8.917, 5.277e-03, -6.442e-03, 1.844e-03, -1.06e-04, 0.0, 0.0, 0.0),
    6: (0.0, -1.627e-03, -1.321e-03, -8.583e-04, 6.041e-04, -8.317e-05, 0.0, 0.0),
    7: (-2.635, -4.199e-03, 5.108e-03, -2.301e-03, 5.242e-04, -4.585e-05, 0.0, 0.0),
    8: (0.0, -1.962e-02, 7.366e-05, 7.34e-04, -1.023e-04, 3.112e-06, 0.0, 0.0),
    9: (0.0, -1.477e-02, -1.939e-04, 2.086e-04, -1.163e-05, -1.405e-07, 0.0, 0.0),
    10: (0.0, 1.872e-03, 2.391e-04, -2.796e-04, 5.937e-05, -3.91e-06, 0.0, 0.0),
    11: (-3.259, -1.35e-02, 2.921e-03, -5.382e-04, 8.817e-05, -5.129e-06, -1.003e-07, 1.194e-08),
    12: (0.0, -1.114e-02, 8.816e-04, -1.528e-05, 4.032e-08, -4.031e-08, 2.154e-09, -3.03e-11),
    13: (-6.036, -8.849e-03, 9.264e-04, -7.625e-05, 3.597e-06, -8.904e-08, 9.13e-10, 0.0),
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
