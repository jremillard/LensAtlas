"""US10948694B2/embodiment-1: miniature camera lens, 6 elements, 3.606 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.606 / 2.2
HALF_FIELD = 39.285

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.564, 0.215, (1.6713, 19.24)),
    (1.217, 0.055, None),
    (1.575, 0.496, (1.5445, 55.99)),
    (8.929, 0.154, None),  # 5
    (1.999, 0.232, (1.5445, 55.99)),
    (2.651, 0.371, None),
    (-5.176, 0.39, (1.5352, 56.09)),
    (-2.362, 0.304, None),
    (-0.821, 0.275, (1.7174, 29.52)),  # 10
    (-1.167, 0.03, None),
    (1.578, 1.039, (1.5352, 56.09)),
    (1.383, 0.828, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.83738, -1.0363e-01, 4.6663e-02, -9.6755e-02, -2.9131e-02, 5.8886e-02, 1.361e-01, -1.4813e-01),
    3: (-1.776, -1.1501e-01, 2.1569e-01, -2.2015e-01, -3.2806e-01, 2.9104e-01, 5.6169e-01, -5.4023e-01),
    4: (1.1058, -1.4906e-01, 2.0887e-01, -2.3059e-01, -1.8208e-01, 1.2656e-01, 2.6122e-01, -1.99e-01),
    5: (-398.0, -1.4706e-01, 5.6682e-02, -1.754e-03, 3.4671e-02, -1.0019e-01, -9.1601e-02, 1.798e-01),
    6: (-3.4101, -1.9445e-01, 1.7104e-03, -6.4036e-02, 1.452e-01, 8.5448e-03, -3.0363e-01, 2.778e-01),
    7: (-0.69362, -8.8342e-02, -1.2845e-01, 2.4773e-02, 1.2532e-01, -1.0729e-01, -9.0644e-02, 1.0835e-01),
    8: (0.0, -1.4588e-01, 7.3824e-03, -6.6008e-02, -2.7436e-02, 4.474e-02, 2.1147e-02, -4.1069e-02),
    9: (3.2864, -1.2567e-01, 2.497e-02, 1.7948e-02, -1.7136e-02, 6.9363e-03, 1.0003e-02, 5.8468e-03),
    10: (-4.564, -8.2085e-02, -9.2994e-03, -2.0737e-02, 1.0752e-02, 6.7469e-03, -9.2229e-03, 4.9221e-04),
    11: (-4.1882, 3.3332e-03, -2.5455e-02, 3.475e-03, 2.2124e-03, 7.6534e-04, 3.8187e-04, -1.4561e-04),
    12: (-12.426, -1.1026e-01, 1.9368e-02, 4.393e-04, -4.0455e-05, -2.7553e-05, -1.8697e-05, 3.8906e-06),
    13: (-5.6953, -4.466e-02, 9.4992e-03, -1.5534e-03, 1.0205e-04, -9.0335e-07, -2.3685e-07, 4.0089e-10),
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
