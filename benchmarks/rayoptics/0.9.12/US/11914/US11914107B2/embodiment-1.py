"""US11914107B2/embodiment-1: miniature camera lens, 9 elements, 6.735 mm, f/1.7. RayOptics 0.9.12.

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
EPD = 6.735 / 1.7
HALF_FIELD = 41.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.773, None),  # 1: stop
    (2.926, 0.695, (1.5444, 56.43)),
    (3.879, 0.074, None),
    (4.372, 0.5, (1.5444, 56.43)),
    (17.928, 0.063, None),  # 5
    (5.502, 0.3, (1.68, 18.4)),
    (3.779, 0.715, None),
    (25.927, 0.455, (1.5444, 56.43)),
    (24.691, 0.283, None),
    (26.805, 0.4, (1.5444, 56.43)),  # 10
    (-10.275, 0.134, None),
    (-5.991, 0.38, (1.6023, 28.29)),
    (-14.992, 0.366, None),
    (-10.342, 0.4, (1.68, 18.4)),
    (-15.327, 0.051, None),  # 15
    (3.721, 0.656, (1.5444, 56.43)),
    (268.037, 1.39, None),
    (-9.852, 0.697, (1.5444, 56.43)),
    (3.773, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.207, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.059585, -6.5076e-04, 1.6555e-04, 9.8866e-06, -2.1605e-06, -1.275e-06, 0.0, 0.0, 0.0, 0.0),
    3: (-4.7623, 1.9565e-04, -2.5231e-03, -1.5161e-03, 1.0816e-03, -2.7288e-04, 4.7627e-05, -4.2645e-06, 0.0, 0.0),
    4: (-8.4654, 6.5198e-03, -4.7141e-03, -4.1929e-04, 6.5713e-04, -9.575e-05, 6.179e-06, 0.0, 0.0, 0.0),
    5: (0.10846, -3.4524e-03, 6.9076e-03, -4.0202e-03, 1.4802e-03, -3.1691e-04, 3.2114e-05, 2.178e-07, 0.0, 0.0),
    6: (-2.3474, -2.3298e-02, 1.0614e-02, -3.8951e-03, 6.2716e-04, 1.7718e-05, -9.7875e-06, 0.0, 0.0, 0.0),
    7: (1.5365, -2.3583e-02, 5.4519e-03, -9.686e-04, -2.4704e-04, 1.8256e-04, -2.0049e-05, 0.0, 0.0, 0.0),
    8: (-0.054686, -1.3809e-02, 3.3845e-03, -4.0607e-03, 1.9584e-03, -6.8218e-04, 1.2359e-04, -6.6464e-06, 0.0, 0.0),
    9: (9.9231, -2.6691e-02, 1.0799e-02, -8.8164e-03, 4.2121e-03, -1.3409e-03, 2.1574e-04, -1.191e-05, 0.0, 0.0),
    10: (0.16528, -3.5413e-02, -4.3535e-03, 8.6702e-03, -9.9717e-03, 5.9014e-03, -1.8454e-03, 2.9051e-04, -1.7946e-05, 0.0),
    11: (6.3102, 1.0165e-02, -3.8303e-02, 1.7389e-02, -5.5836e-03, 1.9939e-03, -5.4016e-04, 7.6465e-05, -4.1514e-06, 0.0),
    12: (0.77187, 3.8475e-02, -5.265e-02, 2.8068e-02, -7.4528e-03, 9.7733e-04, -2.0063e-05, -1.1758e-05, 1.5079e-06, -6.1664e-08),
    13: (5.9878, -2.5794e-03, -2.9636e-02, 2.6089e-02, -1.1689e-02, 3.0884e-03, -4.9031e-04, 4.5974e-05, -2.353e-06, 5.0819e-08),
    14: (4.1915, 3.0544e-03, -5.3405e-03, 6.279e-03, -3.2703e-03, 8.7852e-04, -1.3445e-04, 1.1914e-05, -5.7019e-07, 1.1404e-08),
    15: (9.4545, -8.4024e-03, 4.3253e-03, 1.3161e-04, -6.6357e-04, 2.0605e-04, -3.0003e-05, 2.3583e-06, -9.6627e-08, 1.6209e-09),
    16: (-0.6615, -1.0831e-02, -1.966e-03, 9.1373e-04, -1.7145e-04, 1.7458e-05, -1.0877e-06, 4.3204e-08, -1.0224e-09, 1.089e-11),
    17: (-10.0, 2.2936e-02, -1.1195e-02, 2.7574e-03, -3.9368e-04, 3.347e-05, -1.7057e-06, 5.0394e-08, -7.7503e-10, 4.5336e-12),
    18: (-8.0938, -3.2265e-02, 3.7849e-03, -1.5547e-04, 4.8219e-06, -6.7354e-07, 6.0557e-08, -2.5737e-09, 5.3531e-11, -4.4654e-13),
    19: (-0.97355, -3.4728e-02, 5.9698e-03, -8.1979e-04, 8.3493e-05, -5.9187e-06, 2.7577e-07, -7.9852e-09, 1.2988e-10, -9.0437e-13),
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
