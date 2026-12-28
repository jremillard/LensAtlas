"""US10712534B2/embodiment-1: miniature camera lens, 6 elements, 4.106 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.106 / 2.2
HALF_FIELD = 43.755

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.18, None),  # 1: stop
    (2.072, 0.432, (1.5352, 56.09)),
    (23.499, 0.054, None),
    (5.534, 0.217, (1.6713, 19.24)),
    (3.444, 0.315, None),  # 5
    (-4.475, 0.22, (1.6713, 19.24)),
    (-8.444, 0.181, None),
    (13.196, 0.426, (1.7292, 54.68)),
    (-33.343, 0.737, None),
    (10.968, 0.626, (1.5352, 56.09)),  # 10
    (-2.11, 0.881, None),
    (-1.947, 0.219, (1.713, 53.94)),
    (7.324, 0.137, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.090255, -2.2887e-03, 3.2237e-04, -2.054e-02, 7.4833e-03, 9.1015e-04, -1.832e-03, -1.2638e-03),
    3: (2.3421, 4.5258e-03, -3.3532e-02, 1.8732e-02, -2.5572e-03, -1.1934e-03, -5.7012e-04, 2.0712e-03),
    4: (-10.341, -1.1531e-02, -1.5228e-02, 1.3544e-02, 1.5539e-02, 1.4976e-03, -1.486e-03, -1.7563e-03),
    5: (1.5186, -5.0231e-02, -1.5239e-02, -6.652e-03, 2.2499e-03, 5.8759e-03, 1.9551e-03, -1.7813e-03),
    6: (12.66, -2.1028e-02, 2.8943e-02, -2.1268e-02, -4.1098e-04, 2.2599e-03, 1.4029e-03, 4.1277e-03),
    7: (38.968, -2.1927e-02, 6.9724e-02, 1.3177e-02, -1.1901e-02, 1.1446e-03, -4.6297e-03, 2.9537e-03),
    8: (-12.455, -1.0143e-01, 4.2453e-02, -1.3102e-03, -3.509e-04, 5.6182e-04, -3.9876e-04, 1.3314e-04),
    9: (32.828, -8.6966e-02, 9.7423e-03, -2.5282e-03, 2.6259e-03, -9.2783e-04, 4.7694e-05, 2.3367e-04),
    10: (-7.6643, -2.1945e-02, 6.0395e-03, -3.4257e-03, 3.0193e-04, 6.3824e-06, 3.8318e-06, 5.0075e-08),
    11: (-0.47342, 3.9475e-02, 3.0679e-03, -1.8151e-03, 2.4804e-04, -2.9188e-06, -9.5852e-07, -1.0337e-07),
    12: (-4.4392, -3.3439e-02, 6.2792e-03, 1.1858e-04, -6.6406e-05, -5.9587e-06, 1.2692e-06, -4.6231e-08),
    13: (4.4063, -3.3861e-02, 3.9675e-03, -2.8386e-04, 6.4768e-06, -4.1095e-06, 7.5031e-07, -3.9567e-08),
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
