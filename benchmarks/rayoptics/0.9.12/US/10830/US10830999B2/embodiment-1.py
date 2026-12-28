"""US10830999B2/embodiment-1: miniature camera lens, 6 elements, 3.716 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.716 / 2.2
HALF_FIELD = 38.385

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.603, 0.215, (1.671, 19.243)),
    (1.169, 0.049, None),
    (1.464, 0.491, (1.545, 55.987)),
    (9.16, 0.193, None),  # 5
    (1.824, 0.244, (1.545, 55.987)),
    (2.365, 0.387, None),
    (-5.042, 0.386, (1.535, 56.093)),
    (-2.345, 0.468, None),
    (-1.124, 0.308, (1.717, 29.518)),  # 10
    (-1.119, 0.03, None),
    (4.101, 0.84, (1.72, 41.978)),
    (1.437, 0.778, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.4005, -1.1492e-01, 5.5012e-02, -7.1817e-02, -1.0883e-02, 3.305e-02, 9.4877e-02, -9.5936e-02),
    3: (-2.1786, -1.3424e-01, 2.1067e-01, -2.1005e-01, -2.7235e-01, 3.2627e-01, 5.1017e-01, -5.3007e-01),
    4: (0.84595, -1.7279e-01, 1.9664e-01, -2.1678e-01, -1.6505e-01, 1.5636e-01, 3.2518e-01, -2.4078e-01),
    5: (99.289, -1.684e-01, 1.1171e-01, -3.3493e-02, -1.3093e-02, -8.3351e-02, -3.8804e-02, 1.6764e-01),
    6: (-1.8662, -1.7699e-01, 3.8849e-03, -5.7359e-02, 1.1689e-01, -1.4226e-03, -3.5263e-01, 2.9276e-01),
    7: (-1.2569, -9.2706e-02, -1.1367e-01, 1.5959e-03, 9.1796e-02, -9.6056e-02, -6.5483e-02, 5.9871e-02),
    8: (0.0, -9.3861e-02, -1.0901e-02, -9.9532e-02, -2.2317e-02, 5.13e-02, -2.9424e-03, -1.7823e-02),
    9: (3.1074, -7.3591e-02, 4.4058e-03, 3.5616e-03, -3.5857e-02, 3.1437e-03, 1.4825e-02, 1.497e-02),
    10: (-3.8102, -1.1642e-01, -1.2906e-02, -3.62e-02, 7.3947e-03, 5.7037e-03, -8.2539e-03, 5.2586e-03),
    11: (-3.5187, -2.1289e-02, -2.68e-02, 6.6462e-03, 3.3715e-03, 1.1884e-03, 2.6359e-04, -3.3215e-04),
    12: (-20.833, -9.6728e-02, 2.0585e-02, -1.168e-05, -1.2882e-04, -4.6185e-05, -1.7921e-05, 4.2426e-06),
    13: (-9.2668, -4.2666e-02, 9.0567e-03, -1.6863e-03, 1.3801e-04, 1.5131e-06, -5.6884e-07, -4.4334e-08),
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
