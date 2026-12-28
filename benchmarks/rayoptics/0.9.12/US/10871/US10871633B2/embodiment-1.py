"""US10871633B2/embodiment-1: miniature camera lens, 6 elements, 3.414 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.414 / 2
HALF_FIELD = 40.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.595, 0.21, (1.661, 20.373)),
    (1.225, 0.122, None),
    (1.972, 0.322, (1.72, 43.69)),
    (4.373, 0.103, None),  # 5
    (2.345, 0.422, (1.497, 81.546)),
    (12.082, 0.402, None),
    (-5.922, 0.441, (1.535, 56.093)),
    (-2.453, 0.334, None),
    (-0.729, 0.243, (1.661, 20.373)),  # 10
    (-1.031, 0.03, None),
    (1.508, 0.946, (1.535, 56.093)),
    (1.43, 0.813, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.4063, -1.3074e-01, 1.3636e-01, -1.6499e-01, -4.6734e-03, 1.2358e-01, 7.4173e-02, -1.3209e-01),
    3: (-2.1437, -1.3058e-01, 2.1536e-01, -1.1404e-01, -3.0048e-01, 1.6991e-01, 5.3604e-01, -5.3829e-01),
    4: (2.1011, -1.4843e-01, 1.7113e-01, -1.2784e-01, -8.4905e-02, 1.2608e-02, 2.2936e-02, -5.898e-02),
    5: (-133.36, 2.8587e-03, -1.7554e-02, 9.3339e-02, 4.9184e-02, -2.1931e-01, -2.2086e-01, 3.5478e-01),
    6: (-0.59957, -1.6148e-01, 2.2457e-01, -1.4049e-01, -1.9234e-02, -3.0309e-02, 1.8653e-02, 4.3156e-02),
    7: (-22.146, -9.1029e-02, -4.4823e-02, -1.6062e-02, -2.0792e-02, -2.0517e-02, 1.5423e-02, 6.5363e-03),
    8: (32.03, -1.336e-01, -4.4366e-02, -2.123e-02, -2.7262e-02, 7.2748e-02, 9.4948e-02, -7.5476e-02),
    9: (2.2642, -8.7188e-02, 9.6502e-03, 1.8576e-03, 2.6078e-03, 3.6045e-02, 2.7573e-02, -3.1518e-02),
    10: (-3.7807, -5.682e-02, -6.3485e-03, -7.8016e-03, 1.3568e-02, 7.016e-03, -5.1233e-03, -4.3899e-03),
    11: (-3.3682, -8.3812e-03, -1.2228e-02, 5.0426e-03, 1.436e-03, 5.1351e-04, 6.1706e-04, -1.1592e-05),
    12: (-12.2, -1.2115e-01, 1.7069e-02, 1.3554e-03, 1.169e-04, -3.0078e-05, -2.194e-05, 2.6407e-06),
    13: (-4.9069, -5.6762e-02, 1.3519e-02, -2.3056e-03, 1.4871e-04, 2.6983e-06, -6.3865e-07, -2.1391e-08),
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
