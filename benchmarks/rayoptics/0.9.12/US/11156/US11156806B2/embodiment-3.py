"""US11156806B2/embodiment-3: miniature camera lens, 6 elements, 3.365 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.365 / 2
HALF_FIELD = 41.19

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.199, None),  # 1: stop
    (1.814, 0.585, (1.5444, 55.82)),
    (1.873, 0.055, None),
    (2.969, 0.21, (1.5444, 55.82)),
    (15.058, 0.255, None),  # 5
    (13.396, 0.418, (1.661, 20.53)),
    (3.6, 0.141, None),
    (-6.777, 0.393, (1.7504, 44.94)),
    (-1.844, 0.517, None),
    (25.979, 0.707, (1.5444, 55.82)),  # 10
    (-11.287, 0.269, None),
    (4.09, 0.371, (1.5346, 55.69)),
    (1.794, 0.54, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.283, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-14.1, 5.08e-01, -1.36e+00, 2.65e+00, -2.6e+00, -6.53e-01, 5.64e+00, -8.62e+00, 7.13e+00, -2.7e+00),
    3: (-5.83, -2.42e-01, 8.88e-02, 9.61e-02, 5.91e-01, -1.48e+00, -6.19e-01, 7.33e-01, 6.1e-01, -1.06e-01),
    4: (-76.7, -2.8e-01, 2.49e-01, 8.24e-01, -1.32e+00, -4.04e+00, 1.98e+01, -3.73e+01, 3.28e+01, -1.15e+01),
    5: (-304.0, -2.42e-01, 9.83e-02, 1.67e+00, -4.02e+00, -5.91e+00, 5.34e+01, -1.16e+02, 1.12e+02, -4.18e+01),
    6: (-400.0, -5.17e-01, 3.52e-02, 2.72e+00, -1.19e+01, 2.41e+01, -1.42e+01, -3.23e+01, 5.99e+01, -2.88e+01),
    7: (6.23, -1.22e-01, -2.16e-01, 5.28e-01, -8.73e-01, 4.95e-01, 3.09e-01, -5.04e-01, 1.59e-01, 1.43e-02),
    8: (-274.0, 5.3e-02, -3.71e-02, 1.64e-02, 1.66e-02, -2.11e-02, -2.32e-02, 9.77e-03, 1.18e-02, -5.09e-03),
    9: (-15.7, -3.08e-01, 6.4e-01, -9.52e-01, 1e+00, -5.08e-01, -8.76e-03, 1.22e-01, -4.85e-02, 6.22e-03),
    10: (177.0, -3.42e-02, -6.75e-03, 7.55e-04, 1.6e-04, 4.51e-05, 4.3e-05, 1.32e-05, 9.17e-07, -1.77e-06),
    11: (-107.0, -1.07e-01, 4.67e-02, -1.15e-02, -5.36e-04, 3.92e-04, 5.2e-05, -1.09e-05, -1.49e-06, 4.97e-07),
    12: (-243.0, -3.39e-01, 2.07e-01, -6.3e-02, 9.79e-03, -2.03e-04, -2.2e-04, 4.31e-05, -3.58e-06, 1e-07),
    13: (-30.9, -1.14e-01, 5.17e-02, -1.32e-02, 2.05e-03, -6.27e-05, -3.58e-05, 3.89e-06, 1.79e-07, -2.99e-08),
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
