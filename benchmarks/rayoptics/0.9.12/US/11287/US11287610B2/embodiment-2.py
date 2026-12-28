"""US11287610B2/embodiment-2: miniature camera lens, 6 elements, 3.387 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.387 / 2
HALF_FIELD = 41.145

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.188, None),  # 1: stop
    (1.889, 0.534, (1.5444, 55.82)),
    (1.983, 0.086, None),
    (30.401, 0.21, (1.5444, 55.82)),
    (-4.702, 0.27, None),  # 5
    (11.214, 0.391, (1.661, 20.53)),
    (3.402, 0.114, None),
    (-10.778, 0.429, (1.7504, 44.94)),
    (-1.947, 0.527, None),
    (18.911, 0.625, (1.5444, 55.82)),  # 10
    (-11.291, 0.262, None),
    (3.705, 0.421, (1.5346, 55.69)),
    (1.439, 0.54, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.357, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-10.0, 4.79e-01, -1.41e+00, 2.67e+00, -2.58e+00, -5.57e-01, 5.64e+00, -8.79e+00, 6.84e+00, -2.34e+00),
    3: (-6.09, -2.05e-01, 6.05e-02, 5.39e-03, 4.16e-01, -1.29e+00, -2.51e-01, 9.37e-01, 5.65e-01, -6.62e-01),
    4: (400.0, -3.19e-01, 3.67e-01, 6.78e-01, -1.57e+00, -4.03e+00, 2.24e+01, -3.61e+01, 2.24e+01, -4.02e+00),
    5: (-402.0, -2.67e-01, 1.97e-01, 1.33e+00, -3.5e+00, -5.02e+00, 5.26e+01, -1.15e+02, 1.06e+02, -3.66e+01),
    6: (-400.0, -5.01e-01, 1.09e-01, 2.58e+00, -1.19e+01, 2.43e+01, -1.42e+01, -3.26e+01, 5.96e+01, -2.84e+01),
    7: (5.75, -1.23e-01, -2.73e-01, 5.51e-01, -7.99e-01, 4.47e-01, 2.51e-01, -4.87e-01, 2.11e-01, -1.59e-02),
    8: (-401.0, 7.11e-02, -8.86e-02, 3.83e-02, 2.42e-02, -2.29e-02, -2.56e-02, 8.8e-03, 1.18e-02, -4.78e-03),
    9: (-18.8, -3.13e-01, 6.2e-01, -9.37e-01, 1e+00, -5.11e-01, -8.86e-03, 1.23e-01, -4.78e-02, 5.86e-03),
    10: (96.0, -2.62e-02, -7.89e-03, 1.13e-03, 3.15e-04, 3.01e-05, 4.99e-05, 1.95e-05, 1.56e-06, -3.15e-06),
    11: (-161.0, -1.06e-01, 4.66e-02, -8.31e-03, -8.65e-04, 1.47e-04, 8.85e-05, 1.26e-05, 7.68e-07, -1.38e-06),
    12: (-77.8, -3.35e-01, 1.95e-01, -5.5e-02, 9.17e-03, -6.67e-04, -2.51e-04, 6.91e-05, 1.86e-06, -1.19e-06),
    13: (-11.3, -1.14e-01, 5.66e-02, -1.46e-02, 2.06e-03, -3.77e-05, -3.67e-05, 3.54e-06, 2.63e-07, -3.66e-08),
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
