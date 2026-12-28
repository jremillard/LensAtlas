"""US10203482B2/example-3: miniature camera lens, 6 elements, 4.27 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.27 / 2.2
HALF_FIELD = 39.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.292, None),  # 1: stop
    (1.644, 0.597, (1.5443, 55.86)),
    (6.665, 0.07, None),
    (5.617, 0.24, (1.6503, 21.54)),
    (3.0, 0.302, None),  # 5
    (6.642, 0.443, (1.5348, 55.66)),
    (19.847, 0.391, None),
    (-5.479, 0.348, (1.6391, 23.25)),
    (-24.217, 0.115, None),
    (8.727, 0.658, (1.5348, 55.66)),  # 10
    (-1.193, 0.02, None),
    (-14.37, 0.586, (1.5348, 55.66)),
    (0.998, 0.35, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.739, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -8.188e-03, 2.58e-02, -8.768e-02, 1.079e-01, -5.916e-02, 0.0, 0.0),
    3: (0.0, -2.31e-01, 4.417e-01, -4.102e-01, 1.185e-01, 0.0, 0.0, 0.0),
    4: (0.0, -3.349e-01, 7.641e-01, -7.308e-01, 2.754e-01, -1.219e-02, 0.0, 0.0),
    5: (0.0, -2.019e-01, 5.213e-01, -5.256e-01, 3.002e-01, -6.153e-02, 0.0, 0.0),
    6: (0.0, -1.631e-01, 1.347e-01, -1.761e-01, 1.891e-01, -5.94e-02, 0.0, 0.0),
    7: (0.0, -8.677e-02, -3.464e-02, 6.17e-02, -4.243e-02, 2.314e-02, 0.0, 0.0),
    8: (0.0, -5.25e-02, 1.319e-02, -1.139e-02, -1.164e-02, 2.115e-02, -8.495e-03, 0.0),
    9: (0.0, -1.437e-01, 1.465e-01, -1.926e-01, 1.787e-01, -9.059e-02, 2.335e-02, -2.439e-03),
    10: (0.0, -3.447e-03, -1.445e-02, -8.533e-03, 2.448e-03, 0.0, 0.0, 0.0),
    11: (-7.972, 7.333e-02, -1.335e-02, -6.953e-03, -2.396e-03, 3.25e-03, -8.502e-04, 6.994e-05),
    12: (0.0, -1.014e-01, 2.206e-02, 1.029e-02, -5.037e-03, 7.691e-04, -4.07e-05, -1.855e-08),
    13: (-7.737, -8.458e-02, 3.993e-02, -1.508e-02, 3.747e-03, -5.702e-04, 4.717e-05, -1.601e-06),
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
