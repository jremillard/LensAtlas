"""US11314046B2/embodiment-1: miniature camera lens, 6 elements, 5.375 mm, f/1.75. RayOptics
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
EPD = 5.375 / 1.75
HALF_FIELD = 36.285

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.571, None),  # 1: stop
    (2.214, 1.071, (1.5444, 55.82)),
    (5.366, 0.065, None),
    (5.27, 0.652, (1.6701, 19.39)),
    (4.107, 0.402, None),  # 5
    (24.127, 0.421, (1.5444, 55.82)),
    (-15.489, 0.36, None),
    (-9.876, 0.385, (1.6449, 22.54)),
    (-194.624, 0.341, None),
    (8.733, 0.696, (1.5444, 55.82)),  # 10
    (-2.55, 0.396, None),
    (-4.662, 0.581, (1.5444, 55.82)),
    (2.396, 0.497, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.368, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.3626, 1.8708e-03, 3.2365e-03, -3.8837e-03, 2.9064e-03, -4.7303e-04, -8.2095e-04, 6.1057e-04, -1.7346e-04, 1.7731e-05),
    3: (-32.288, -3.258e-02, 2.1683e-02, -4.2123e-03, -1.7061e-02, 2.8786e-02, -2.5144e-02, 1.2841e-02, -3.5995e-03, 4.2704e-04),
    4: (-8.7054, -4.692e-02, 2.9321e-02, -7.5993e-03, -6.42e-03, 1.1063e-02, -9.3392e-03, 4.9545e-03, -1.4848e-03, 1.8917e-04),
    5: (6.5508, -1.7061e-02, 5.8504e-03, 2.1847e-03, -6.3297e-03, 6.0693e-03, -3.5993e-03, 1.3046e-03, -2.6184e-04, 2.1166e-05),
    6: (-61.187, -3.2446e-02, -3.9333e-03, 2.4737e-02, -1.0778e-01, 1.9717e-01, -2.0803e-01, 1.2827e-01, -4.3089e-02, 6.0953e-03),
    7: (-499.93, -5.5335e-02, 1.2581e-03, 3.8735e-02, -1.1676e-01, 1.5531e-01, -1.2151e-01, 5.7147e-02, -1.4906e-02, 1.6529e-03),
    8: (-200.1, -1.0403e-01, 4.0316e-02, -3.6116e-02, 4.2812e-02, -4.755e-02, 3.3722e-02, -1.301e-02, 2.5125e-03, -1.9287e-04),
    9: (212.73, -8.3476e-02, 1.836e-02, -7.1663e-03, 8.1415e-03, -8.8028e-03, 5.5247e-03, -1.7747e-03, 2.7469e-04, -1.6164e-05),
    10: (-200.0, 2.5474e-02, -3.2417e-02, 1.2975e-02, 7.2937e-04, -3.3557e-03, 1.6248e-03, -3.9151e-04, 4.8214e-05, -2.3762e-06),
    11: (-1.6719, 5.3607e-02, -2.7795e-02, 4.1219e-03, 4.632e-03, -2.7091e-03, 6.3019e-04, -7.4318e-05, 4.3401e-06, -9.7224e-08),
    12: (0.26658, -6.7188e-02, 3.7422e-03, 9.0192e-03, -3.1471e-03, 5.2184e-04, -5.0493e-05, 2.92e-06, -9.3903e-08, 1.2952e-09),
    13: (-9.6777, -5.5774e-02, 2.0014e-02, -5.2667e-03, 9.5874e-04, -1.1654e-04, 8.7021e-06, -3.5505e-07, 6.1813e-09, -9.1097e-12),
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
