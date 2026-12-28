"""US10613298B2/embodiment-2: miniature camera lens, 6 elements, 4.356 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.356 / 2.2
HALF_FIELD = 41.68

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (2.016, 0.453, (1.713, 53.87)),
    (7.493, 0.056, None),
    (8.368, 0.3, (1.6448, 22.44)),
    (3.532, 0.35, None),  # 5
    (-58.906, 0.732, (1.5439, 55.95)),
    (-4.598, 0.277, None),
    (-4.559, 0.383, (1.6355, 23.97)),
    (-18.049, 0.363, None),
    (2.721, 0.593, (1.5352, 56.12)),  # 10
    (-16.978, 0.689, None),
    (-1.43, 0.276, (1.741, 52.64)),
    (-5.91, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.14, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.72179, -2.4329e-03, -2.9906e-03, -2.8769e-02, -5.7392e-03, -6.126e-03, 1.1516e-02, -1.0909e-02),
    3: (5.9769, -1.3113e-01, 8.5185e-02, -4.0356e-02, -3.256e-02, 1.4198e-02, 7.52e-03, -7.1939e-03),
    4: (35.036, -1.4588e-01, 1.9364e-01, -6.0818e-02, -2.9803e-02, 1.9458e-02, 1.8208e-02, -1.379e-02),
    5: (5.8278, -2.9337e-02, 7.4326e-02, -2.8696e-02, 1.9901e-02, -3.5284e-02, 4.5335e-02, -1.6734e-02),
    6: (0.0, -6.6543e-02, -1.2319e-02, -1.6934e-02, -1.0999e-02, 3.4922e-02, -1.6732e-02, 1.7462e-02),
    7: (-38.074, -8.3717e-02, -1.6581e-02, 1.2936e-02, 6.6004e-03, -1.3751e-02, 9.0856e-03, -1.0641e-03),
    8: (-69.799, -1.2523e-01, 7.2408e-02, -1.3278e-02, -4.7379e-04, 2.3239e-03, -1.295e-03, 1.1792e-04),
    9: (-209.98, -1.1833e-01, 5.9504e-02, -1.452e-03, -2.1688e-03, -3.2019e-04, 1.1657e-04, 1.2967e-08),
    10: (-4.1724, -6.3252e-02, 5.2063e-03, -1.0007e-03, -9.6328e-04, 6.4409e-04, -1.8518e-04, 1.5536e-05),
    11: (0.0, 2.8e-02, -2.9678e-02, 9.0821e-03, -1.5786e-03, 1.6933e-04, -1.6568e-05, 1.1245e-06),
    12: (-1.7293, 2.2064e-02, -1.57e-02, 5.8183e-03, -9.9006e-04, 8.9662e-05, -4.2323e-06, 8.3154e-08),
    13: (-12.73, 5.5996e-03, -8.2012e-03, 2.658e-03, -5.1154e-04, 5.2714e-05, -2.6587e-06, 5.9484e-08),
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
