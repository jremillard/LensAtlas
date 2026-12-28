"""US10409040B2/embodiment-3: miniature camera lens, 6 elements, 3.798 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.798 / 2.1
HALF_FIELD = 38.24

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.948, 0.24, (1.6355, 23.97)),
    (1.223, 0.049, None),
    (1.316, 0.578, (1.5533, 71.68)),
    (-71.123, 0.521, None),  # 5
    (4.277, 0.24, (1.651, 21.51)),
    (3.211, 0.394, None),
    (-2.062, 0.3, (1.8513, 40.1)),
    (-1.669, 0.03, None),
    (2.58, 0.398, (1.5352, 56.09)),  # 10
    (3.389, 0.718, None),
    (-6.826, 0.3, (1.5352, 56.09)),
    (2.907, 0.169, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-13.864, 4.537e-02, -1.028e-01, -2.4314e-03, 1.0306e-01, -5.0436e-02, -6.7682e-02, 5.7544e-02),
    3: (-6.6502, -3.3899e-02, 1.3145e-02, -7.1451e-02, 6.9944e-02, -1.9857e-02, -2.2431e-02, 2.9779e-02),
    4: (-5.9731, 3.5477e-02, 5.2551e-02, -5.137e-02, 5.3666e-04, 7.2391e-03, 1.3254e-02, -1.2771e-02),
    5: (0.0, -3.8771e-02, 1.9919e-02, 1.4537e-02, -3.3866e-02, 4.0407e-03, -8.3297e-03, 2.9134e-03),
    6: (0.0, -2.0079e-01, 6.9203e-03, 4.9861e-02, -3.8136e-02, 8.4982e-03, 3.3331e-02, -2.4794e-02),
    7: (0.0, -1.7358e-01, 1.5773e-02, -1.2341e-02, 1.3134e-02, 7.9337e-03, 1.6644e-03, -1.2684e-03),
    8: (1.623, 1.6391e-01, -5.0185e-02, -4.7733e-03, -1.5175e-03, 4.9965e-03, 3.8444e-03, -1.3449e-03),
    9: (-3.5138, 1.9334e-02, 1.605e-02, -3.9887e-03, -3.5117e-03, 9.0509e-04, 7.4778e-04, -4.3111e-04),
    10: (0.0, -7.3902e-02, 1.2366e-02, -3.7568e-03, -3.2131e-04, 2.2973e-04, -9.0097e-06, -1.4123e-05),
    11: (0.0, -3.5519e-02, 3.9982e-03, -8.7719e-04, 1.5767e-04, 1.3808e-05, -7.2138e-06, -3.3723e-09),
    12: (7.2583, -8.5458e-02, 2.492e-02, 9.9501e-04, -4.3134e-04, -4.2577e-05, -1.5332e-06, 1.4865e-06),
    13: (-18.822, -5.4151e-02, 9.124e-03, -7.5261e-04, -4.5774e-05, 1.715e-06, 2.0186e-07, 8.2404e-08),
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
