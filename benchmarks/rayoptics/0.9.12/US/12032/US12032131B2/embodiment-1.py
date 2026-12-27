"""US12032131B2/embodiment-1: miniature camera lens, 8 elements, 7.391 mm, f/2.43. RayOptics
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
EPD = 7.391 / 2.43
HALF_FIELD = 15.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.624, None),  # 1: stop
    (1.976, 1.012, (1.5444, 55.82)),
    (17.264, 0.04, None),
    (11.939, 0.346, (1.5876, 29.04)),
    (-32.863, 0.05, None),  # 5
    (5.392, 0.232, (1.67, 19.39)),
    (2.266, 0.564, None),
    (-17.003, 0.672, (1.67, 19.39)),
    (-33.223, 0.754, None),
    (5.214, 0.23, (1.5444, 55.82)),  # 10
    (2.362, 0.356, None),
    (-5.234, 0.813, (1.67, 19.39)),
    (-3.969, 0.05, None),
    (-21.438, 0.643, (1.5444, 55.82)),
    (-23.696, 0.38, None),  # 15
    (-3.609, 0.452, (1.67, 19.39)),
    (-4.419, 0.1, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.29, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.13383, 1.0211e-03, 8.5589e-04, -1.564e-03, 2.8403e-03, -3.398e-03, 2.6433e-03, -1.3304e-03, 3.8423e-04, -5.0519e-05),
    3: (-79.077, -5.5544e-03, 1.7907e-02, -2.1537e-02, 2.7055e-02, -2.7816e-02, 1.8901e-02, -8.0071e-03, 1.8655e-03, -1.8102e-04),
    4: (-39.53, 1.0612e-04, 2.0678e-05, 1.5968e-04, -4.9847e-04, 7.8511e-04, -6.7119e-04, 3.4191e-04, -8.4979e-05, 1.2746e-05),
    5: (10.916, 1.2808e-05, 2.8919e-04, -1.032e-03, 2.9866e-03, -4.0626e-03, 3.5151e-03, -1.7308e-03, 4.909e-04, -5.2776e-05),
    6: (-19.926, -7.0956e-02, 1.0117e-01, -8.323e-02, 9.2983e-02, -1.2119e-01, 1.202e-01, -7.4539e-02, 2.5403e-02, -3.6088e-03),
    7: (-0.065287, -8.7134e-02, 1.24e-01, -1.3172e-01, 2.5718e-01, -4.4373e-01, 5.2474e-01, -3.7424e-01, 1.4567e-01, -2.3173e-02),
    8: (70.6, -1.8403e-03, 2.9751e-04, 1.2879e-03, 1.0146e-03, 4.4676e-04, 6.2491e-05, -5.8945e-05, -9.6059e-05, -1.4249e-04),
    9: (-8.9573, 2.9077e-03, 2.5881e-03, -9.103e-05, 5.6377e-04, 7.0307e-04, 2.0592e-04, -4.168e-04, -4.5052e-04, 8.5962e-05),
    10: (-2.1783, -2.5537e-01, 1.3808e-01, -1.8704e-01, 4.7725e-01, -8.374e-01, 9.6268e-01, -6.6768e-01, 2.5e-01, -3.8999e-02),
    11: (-22.029, -6.2485e-02, -1.5382e-01, 3.252e-01, -3.8683e-01, 2.9669e-01, -1.2248e-01, 2.1555e-02, -2.119e-04, -2.3693e-04),
    12: (-12.041, -1.5482e-02, 4.9015e-03, -5.8696e-02, 4.5094e-02, -2.1986e-02, 9.8785e-03, -3.0405e-03, 4.9165e-04, -3.1442e-05),
    13: (-31.058, -4.4892e-02, 3.2864e-02, -6.9013e-02, 6.0329e-02, -2.7674e-02, 6.9089e-03, -7.8458e-04, 7.304e-06, 3.7504e-06),
    14: (30.737, -1.9197e-02, -2.0956e-02, -2.6126e-02, 3.7842e-02, -1.8304e-02, 4.8821e-03, -7.7195e-04, 6.664e-05, -2.3578e-06),
    15: (25.815, -4.642e-02, 1.6004e-03, -8.4215e-03, 9.3145e-03, -5.0056e-03, 1.7036e-03, -3.5957e-04, 4.2515e-05, -2.0771e-06),
    16: (0.66535, -2.8574e-03, -3.8835e-05, 1.0572e-05, 1.756e-05, 5.6117e-06, 1.2722e-06, 2.3816e-07, 3.3055e-08, -2.1291e-09),
    17: (1.6787, 2.4395e-03, 1.013e-04, -3.5739e-05, -3.3012e-06, -5.2141e-07, -2.1015e-08, 1.2718e-08, 8.5625e-09, 3.0839e-09),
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
