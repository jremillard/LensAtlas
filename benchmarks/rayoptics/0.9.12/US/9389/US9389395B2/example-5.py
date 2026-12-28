"""US9389395B2/example-5: miniature camera lens, 4 elements, 2.69 mm, f/2.31. RayOptics 0.9.12.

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
EPD = 2.69 / 2.31
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.115, None),  # 1: stop
    (1.283, 0.502, (1.5438, 55.57)),
    (-13.026, 0.028, None),
    (12.004, 0.19, (1.6349, 23.97)),
    (2.38, 0.431, None),  # 5
    (-2.341, 0.795, (1.5348, 55.66)),
    (-0.646, 0.016, None),
    (2.628, 0.374, (1.5348, 55.66)),
    (0.565, 0.26, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 0.671, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -3.508e-02, 1.467e-01, -1.712e+00, 4.703e+00, -6.693e+00, 0.0, 0.0),
    3: (0.0, 4.801e-01, -6.082e+00, 1.918e+01, -3.018e+01, 1.84e+01, 0.0, 0.0),
    4: (0.0, 7.203e-01, -6.676e+00, 2.016e+01, -3.003e+01, 1.924e+01, 0.0, 0.0),
    5: (0.0, 4.629e-01, -1.764e+00, 3.438e+00, 8.854e-01, -1.273e+01, 1.809e+01, -7.426e+00),
    6: (0.0, 1.164e-01, -2.306e-01, -6.057e-01, 2.361e+00, -2.363e+00, 5.751e-01, 0.0),
    7: (-3.811, -1.9e-01, -4.011e-01, 1.934e+00, -3.932e+00, 4.239e+00, -2.185e+00, 4.204e-01),
    8: (0.0, -6.137e-01, 5.734e-01, -4.925e-01, 3.628e-01, -1.642e-01, 3.873e-02, -3.681e-03),
    9: (-4.92, -2.815e-01, 2.572e-01, -1.816e-01, 8.481e-02, -2.473e-02, 4.022e-03, -2.741e-04),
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
