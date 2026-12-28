"""US11372205B2/embodiment-3: miniature camera lens, 6 elements, 3.5 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.5 / 1.8
HALF_FIELD = 41.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.232, None),  # 1: stop
    (1.838, 0.262, (1.5445, 55.99)),
    (2.027, 0.06, None),
    (1.91, 0.22, (1.6614, 20.41)),
    (1.38, 0.06, None),  # 5
    (1.575, 0.687, (1.5445, 55.99)),
    (149.193, 0.347, None),
    (49.801, 0.25, (1.6355, 23.97)),
    (4.878, 0.254, None),
    (-32.242, 1.099, (1.5445, 55.99)),  # 10
    (-0.947, 0.196, None),
    (-35.3, 0.451, (1.5352, 56.12)),
    (0.968, 0.555, None),
    (0.0, 0.2, (1.5168, 64.17)),
    (0.0, 0.36, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.20924, 1.8358e-02, -5.7825e-02, 2.4016e-02, -1.1416e-02, 0.0, 0.0, 0.0),
    3: (-2.8227, 9.3216e-02, -3.8141e-01, 3.3432e-01, -8.2513e-02, 0.0, 0.0, 0.0),
    4: (1.2118, -1.4992e-01, -8.9183e-02, -1.6108e-02, 3.0228e-01, -2.5435e-01, 6.2206e-02, 0.0),
    5: (-2.0059, -2.5254e-01, 2.1535e-01, -1.99e-02, -5.1953e-02, 0.0, 0.0, 0.0),
    6: (-6.9071, -4.6304e-03, -2.376e-04, 1.1086e-02, -4.5488e-04, -3.9104e-02, 0.0, 0.0),
    7: (-10.0, -6.4728e-02, 3.4713e-02, -1.6064e-01, 1.88e-01, -1.3212e-01, 3.8229e-02, 0.0),
    8: (10.0, -3.3515e-01, 3.429e-01, -6.37e-01, 6.3918e-01, -2.6087e-01, 2.8439e-02, 0.0),
    9: (-3.3403, -3.0919e-01, 4.0553e-01, -5.8159e-01, 5.3579e-01, -2.3504e-01, 3.8209e-02, 0.0),
    10: (25.0, -1.0903e-01, 1.3248e-01, -1.8004e-01, 1.0791e-01, -2.36e-02, 0.0, 0.0),
    11: (-4.0707, -1.2841e-01, 1.072e-01, -9.8712e-02, 6.6028e-02, -3.1077e-02, 9.096e-03, -1.1108e-03),
    12: (-1.7622, -6.5272e-02, -7.3911e-03, 1.4737e-02, -4.1978e-03, 5.1507e-04, -2.4592e-05, 0.0),
    13: (-5.2077, -5.6278e-02, 1.999e-02, -5.6022e-03, 1.1163e-03, -1.4849e-04, 1.1543e-05, -3.8679e-07),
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
