"""US10203482B2/example-9: miniature camera lens, 6 elements, 3.86 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.86 / 2.2
HALF_FIELD = 38.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.27, None),  # 1: stop
    (1.418, 0.605, (1.5443, 55.86)),
    (6.949, 0.032, None),
    (9.339, 0.223, (1.6391, 23.25)),
    (3.376, 0.307, None),  # 5
    (8.309, 0.36, (1.5348, 55.66)),
    (21.223, 0.335, None),
    (-5.882, 0.32, (1.6391, 23.25)),
    (-14.711, 0.119, None),
    (11.304, 0.523, (1.5348, 55.66)),  # 10
    (-1.329, 0.062, None),
    (-12.951, 0.508, (1.5348, 55.66)),
    (1.06, 0.3, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.596, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.9531, 3.395e-02, 6.286e-02, -2.029e-01, 3.16e-01, -2.175e-01, 0.0, 0.0),
    3: (0.0, -3.642e-01, 8.69e-01, -1.054e+00, 4.108e-01, 0.0, 0.0, 0.0),
    4: (0.0, -3.934e-01, 1.136e+00, -1.318e+00, 5.291e-01, 5.611e-02, 0.0, 0.0),
    5: (0.0, -1.082e-01, 5.019e-01, -5.123e-01, 2.587e-01, 6.857e-02, 0.0, 0.0),
    6: (0.0, -1.828e-01, 6.653e-02, -8.182e-02, 7.324e-02, 6.212e-02, 0.0, 0.0),
    7: (0.0, -1.166e-01, -1.224e-01, 2.065e-01, -2.23e-01, 1.464e-01, 0.0, 0.0),
    8: (0.0, -5.136e-02, -5.208e-02, 4.408e-02, -1.32e-01, 1.448e-01, -4.854e-02, 0.0),
    9: (0.0, -1.435e-01, 1.393e-01, -2.507e-01, 2.88e-01, -1.715e-01, 5.253e-02, -6.757e-03),
    10: (0.0, -5.24e-03, -1.902e-02, -2.17e-02, 7.136e-03, 0.0, 0.0, 0.0),
    11: (-9.435, 8.597e-02, -1.548e-02, -1.697e-02, -6.481e-03, 1.079e-02, -3.443e-03, 3.457e-04),
    12: (0.0, -1.465e-01, 3.878e-02, 2.208e-02, -1.329e-02, 2.515e-03, -1.661e-04, -1.454e-07),
    13: (-7.741, -1.203e-01, 6.928e-02, -3.218e-02, 9.897e-03, -1.866e-03, 1.92e-04, -8.138e-06),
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
