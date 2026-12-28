"""US11054610B2/embodiment-2: miniature camera lens, 6 elements, 4.5 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 4.5 / 1.9
HALF_FIELD = 37.97

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.316, None),  # 1: stop
    (2.027, 0.314, (2.1926, 38)),
    (3.287, 0.14, None),
    (15.098, 0.567, (1.5119, 55.9)),
    (45.756, 0.035, None),  # 5
    (6.425, 0.24, (1.8273, 23.5)),
    (2.695, 0.231, None),
    (14.109, 0.344, (1.5116, 55.8)),
    (-10.073, 0.319, None),
    (-5.048, 0.561, (1.6796, 21.4)),  # 10
    (-7.918, 0.368, None),
    (1.244, 0.693, (1.4121, 55.7)),
    (1.088435, 0.588, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.589, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.19428, -1.4528682e-02, 5.963228e-03, -1.2017472e-02, 1.4930956e-02, -9.85098e-03, 3.659462e-03, -1.28e-03),
    3: (3.352, -2.1168476e-02, -4.6431989e-02, 3.7915429e-02, 5.471377e-03, -1.3377262e-02, 3.416628e-03, -1.481558e-03),
    4: (-7.4868, 1.3956828e-02, -3.2737058e-02, 1.0660584e-02, 4.6092143e-02, -2.3887357e-02, -1.421626e-03, -5.06036e-04),
    5: (1181.5, -1.204678e-02, 8.998365e-03, -1.2932576e-01, 7.4631838e-02, 1.5165435e-02, -1.4477992e-02, 4.54e-04),
    6: (13.36, -1.1473892e-01, 5.765217e-03, -3.5901396e-02, -3.1967342e-02, 8.6564387e-02, -3.1418439e-02, 2.19717e-06),
    7: (-12.62, -9.962137e-03, 3.7420553e-02, -1.2903816e-01, 1.956729e-01, -1.2991698e-01, 3.2647371e-02, 9.95248e-04),
    8: (-198.39, -2.8167702e-02, -1.441613e-03, 8.1202517e-02, -5.6282274e-02, -3.144975e-03, 2.4614423e-02, -1.37e-02),
    9: (30.774, -2.370897e-02, -6.5897652e-02, 1.3022444e-01, -9.7139362e-02, 4.1533535e-02, -7.361725e-03, -1.39e-04),
    10: (-164.36, 1.0500942e-01, -2.9262983e-01, 3.9551527e-01, -4.3808474e-01, 3.0509563e-01, -1.16e-01, 1.8076787e-02),
    11: (-219.96, -1.036536e-01, 2.0537758e-01, -2.6256693e-01, 1.7472396e-01, -6.5162892e-02, 1.2646833e-02, -9.9e-04),
    12: (-8.8032, -1.036536e-01, 2.9109531e-02, -3.47951e-03, 4.3132e-05, 4.765e-05, 2.97386e-06, -9.75e-07),
    13: (-4.7526, -1.3187038e-01, 1.6832182e-02, -2.68007e-03, 1.88e-04, 2.84e-06, -7.61e-07, 3.12e-09),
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
