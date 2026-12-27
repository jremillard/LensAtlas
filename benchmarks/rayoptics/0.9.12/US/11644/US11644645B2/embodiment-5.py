"""US11644645B2/embodiment-5: wide-angle lens, 4 elements, 1.415 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 1.415 / 2.2
HALF_FIELD = 57.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.95, None),  # 1: stop
    (-8.078, 0.434, (1.5444, 55.82)),
    (4.039, 0.602, None),
    (-11.829, 0.568, (1.5444, 55.82)),
    (-23.657, 0.085, None),  # 5
    (1.244, 0.878, (1.5444, 55.82)),
    (-0.816, 0.03, None),
    (1.059, 0.266, (1.67, 19.39)),
    (0.522, 0.381, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 0.573, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-97.028, 3.8559e-01, -2.614e-01, -3.3558e-01, 1.8712e+00, -3.639e+00, 4.0934e+00, -2.751e+00, 1.0245e+00, -1.6238e-01),
    3: (19.847, 6.4182e-01, 4.1625e-01, -5.5612e+00, 3.1555e+00, 1.2969e+02, -6.4068e+02, 1.393e+03, -1.4744e+03, 6.1179e+02),
    4: (99.0, -4.9423e-01, 4.2453e+00, -1.4541e+02, 2.113e+03, -1.7478e+04, 8.087e+04, -2.0236e+05, 2.4289e+05, -8.835e+04),
    5: (-144.99, -1.0999e+00, -2.5699e+00, 5.0012e+01, -4.4723e+02, 2.3825e+03, -7.9708e+03, 1.6291e+04, -1.8555e+04, 8.9937e+03),
    6: (-6.1684, -1.7737e-01, -2.3599e-01, 2.7783e+00, -1.2871e+01, 3.0071e+01, -3.9626e+01, 2.89e+01, -9.6428e+00, 6.6919e-01),
    7: (-1.6921, 9.2315e-01, -3.8864e+00, 1.4357e+01, -4.0282e+01, 7.647e+01, -9.6482e+01, 7.8349e+01, -3.7205e+01, 7.8455e+00),
    8: (-5.9044, -3.7717e-01, -1.5211e+00, 6.1613e+00, -1.4573e+01, 1.988e+01, -1.4157e+01, 4.3362e+00, -1.2735e-01, -9.2003e-02),
    9: (-3.3673, -5.4589e-01, 5.4574e-01, -4.3853e-01, 2.0077e-01, 4.8208e-02, -1.1707e-01, 6.0845e-02, -1.3921e-02, 1.2114e-03),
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
