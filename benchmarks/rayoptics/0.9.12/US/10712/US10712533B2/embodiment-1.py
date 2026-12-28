"""US10712533B2/embodiment-1: miniature camera lens, 6 elements, 4.272 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 4.272 / 1.9
HALF_FIELD = 39.425

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.294, None),  # 1: stop
    (2.02, 0.497, (1.6823, 66.39)),
    (3.167, 0.117, None),
    (5.545, 0.541, (1.7076, 70)),
    (48.474, 0.048, None),  # 5
    (6.598, 0.228, (1.7508, 29.26)),
    (2.737, 0.223, None),
    (9.056, 0.436, (1.5937, 70)),
    (-13.325, 0.396, None),
    (-4.012, 0.441, (1.4817, 40)),  # 10
    (-6.584, 0.272, None),
    (1.256, 0.755, (1.5089, 45.2)),
    (1.092, 0.594, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.59, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.15151, -1.2426181e-02, 6.249918e-03, -1.2692931e-02, 1.4648732e-02, -9.631983e-03, 4.003493e-03, -1.077137e-03),
    3: (3.5504, -2.140348e-02, -4.5611714e-02, 3.9903221e-02, 6.653343e-03, -1.2809781e-02, 3.567938e-03, -1.446222e-03),
    4: (3.5214, 1.996231e-02, -3.8637388e-02, 6.081667e-03, 4.4283726e-02, -2.3670776e-02, -7.06944e-04, 1.29014e-04),
    5: (1138.6, -9.93242e-03, 1.3390982e-02, -1.2850382e-01, 7.4225433e-02, 1.4775237e-02, -1.4682127e-02, 3.56112e-04),
    6: (13.721, -1.1544234e-01, 4.652207e-03, -3.5834962e-02, -3.1459118e-02, 8.6811929e-02, -3.1293404e-02, 1.37179e-04),
    7: (-19.568, -1.7549846e-02, 3.9571572e-02, -1.2598721e-01, 1.9672028e-01, -1.2989802e-01, 3.2630927e-02, 8.58404e-04),
    8: (-162.41, -2.8482488e-02, -9.845178e-03, 6.8921834e-02, -6.0240826e-02, -2.05189e-03, 2.7034e-02, -1.0852021e-02),
    9: (66.994, -1.7085276e-02, -7.8640363e-02, 1.2627456e-01, -9.7301837e-02, 4.1837107e-02, -7.182354e-03, -9.32888e-05),
    10: (-55.647, 1.0148499e-01, -2.9722487e-01, 3.9519902e-01, -4.3754926e-01, 3.0537575e-01, -1.1600474e-01, 1.7981389e-02),
    11: (9.2993, -1.1428325e-01, 2.091037e-01, -2.622457e-01, 1.7461086e-01, -6.5191641e-02, 1.27e-02, -9.81e-04),
    12: (-7.2482, -1.1428325e-01, 2.9182259e-02, -3.503355e-03, 3.7285e-05, 4.53e-05, 2.61e-06, -9.89e-07),
    13: (-4.6803, -1.2761476e-01, 1.7079545e-02, -2.698379e-03, 1.80963e-04, 2.27e-06, -7.34e-07, 1.24e-08),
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
