"""US9823443B2/embodiment-5: miniature camera lens, 5 elements, 3.88 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 3.88 / 1.99
HALF_FIELD = 41.49

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.11, 0.77, (1.61788, 63.44)),  # 1
    (-2000.0, 0.05, None),  # 2: stop
    (0.0, 0.28, (1.6428, 22.4)),
    (4.607, 0.182, None),
    (-65.206, 0.609, (1.5441, 56.09)),  # 5
    (-5.508, 0.487, None),
    (3.017, 0.392, (1.6428, 22.4)),
    (1.955, 0.281, None),
    (1.558, 0.753, (1.5441, 56.09)),
    (1.412, 0.192, None),  # 10
    (0.0, 0.11, (1.5168, 64.2)),
    (0.0, 0.725, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.30709, -2.14e-02, 5.25e-03, -3.13e-02, 1.53e-02, 1.19e-03, -5.54e-03, -2.67e-13),
    2: (-1.0, -7.27e-02, 1.31e-01, -9.62e-02, -3.59e-01, 6.48e-01, -3.15e-01, -1.2e-09),
    3: (99.0, -1.86e-02, 3.52e-01, -9.58e-01, 1.83e+00, -2.85e+00, 2.83e+00, -1.19e+00),
    4: (23.57458, -4.02e-03, 1.61e-02, 1.87e-01, -9.38e-01, 1.2e+00, -5.63e-01, 0.0),
    5: (79.34745, -1.04e-01, 1.58e-01, -1.1e+00, 3.74e+00, -7.14e+00, 6.8e+00, -2.48e+00),
    6: (23.76189, -8.28e-02, -9.3e-03, 1.3e-01, -4.05e-01, 6.62e-01, -5.39e-01, 1.85e-01),
    7: (-53.9959, 3.76e-02, -7.54e-02, 5.8e-02, -9.86e-02, 8.39e-02, -3.43e-02, 4.8e-03),
    8: (-33.92257, -5.68e-02, 1.34e-01, -1.74e-01, 1.08e-01, -3.75e-02, 6.87e-03, -5.18e-04),
    9: (-12.34681, -2.46e-01, 1.34e-01, -7.03e-02, 3.07e-02, -7.83e-03, 1.02e-03, -5.31e-05),
    10: (-6.97022, -8.29e-02, 1.79e-02, -1.23e-03, -1.43e-03, 4.99e-04, -6.76e-05, 3.62e-06),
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
