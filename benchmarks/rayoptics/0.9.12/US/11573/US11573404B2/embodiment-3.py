"""US11573404B2/embodiment-3: miniature camera lens, 6 elements, 5.575 mm, f/1.93. RayOptics
0.9.12.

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
EPD = 5.575 / 1.93
HALF_FIELD = 38.74

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.638, None),  # 1: stop
    (1.918, 0.888, (1.5444, 55.82)),
    (7.296, 0.119, None),
    (5.847, 0.288, (1.67, 19.39)),
    (3.191, 0.431, None),  # 5
    (13.045, 0.4, (1.6153, 25.94)),
    (14.409, 0.161, None),
    (-64.152, 0.4, (1.6359, 23.82)),
    (-122.341, 0.299, None),
    (-20.615, 0.936, (1.5444, 55.82)),  # 10
    (-4.15, 0.665, None),
    (4.295, 0.728, (1.5346, 55.69)),
    (1.712, 0.6, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.372, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.78292, 5.7501e-03, 5.174e-02, -1.2912e-01, 1.9587e-01, -1.8095e-01, 1.0461e-01, -3.7129e-02, 7.4498e-03, -6.5245e-04),
    3: (0.0, -5.1508e-02, 5.4857e-02, -4.4826e-02, 3.1584e-02, -1.1562e-02, -4.4643e-03, 6.8883e-03, -2.7846e-03, 3.9068e-04),
    4: (0.0, -7.2992e-02, 4.3078e-02, 1.1152e-01, -2.8565e-01, 3.5929e-01, -2.7897e-01, 1.3418e-01, -3.6558e-02, 4.2952e-03),
    5: (0.0, -4.7217e-02, 1.341e-01, -2.9996e-01, 6.7187e-01, -9.6617e-01, 8.7077e-01, -4.797e-01, 1.5085e-01, -2.0906e-02),
    6: (0.0, -7.4885e-02, 1.0511e-01, -3.0798e-01, 5.927e-01, -7.4651e-01, 5.9715e-01, -2.8708e-01, 7.5793e-02, -8.4319e-03),
    7: (0.0, -9.2006e-02, 2.6113e-02, 2.248e-02, -1.6362e-01, 2.9479e-01, -2.7777e-01, 1.5313e-01, -4.5833e-02, 5.6703e-03),
    8: (0.0, -1.0004e-01, 6.0673e-02, -6.275e-02, 4.3723e-02, -1.2629e-02, 6.8599e-03, -6.0545e-03, 2.2363e-03, -2.8434e-04),
    9: (0.0, -7.3072e-02, 6.1945e-02, -6.6439e-02, 5.7177e-02, -2.7498e-02, 7.1978e-03, -9.6277e-04, 4.746e-05, 7.2275e-07),
    10: (0.0, -3.548e-02, 2.3753e-02, -2.5175e-02, 1.4708e-02, -4.6335e-03, 9.3742e-04, -1.4578e-04, 1.6751e-05, -9.3531e-07),
    11: (0.0, -2.5637e-02, 3.0327e-02, -1.9364e-02, 7.2925e-03, -1.7748e-03, 3.2101e-04, -4.5266e-05, 4.2338e-06, -1.7884e-07),
    12: (0.0, -1.4726e-01, 6.8428e-02, -2.4542e-02, 6.1125e-03, -9.9488e-04, 1.0331e-04, -6.5944e-06, 2.3593e-07, -3.6263e-09),
    13: (-5.8653, -5.0099e-02, 1.9167e-02, -5.3195e-03, 1.0031e-03, -1.2892e-04, 1.1081e-05, -6.0662e-07, 1.9027e-08, -2.5888e-10),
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
