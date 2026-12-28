"""US10281679B1/embodiment-1: miniature camera lens, 7 elements, 3.852 mm, f/2.18. RayOptics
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
EPD = 3.852 / 2.18
HALF_FIELD = 37.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.025, None),  # 1: stop
    (4.757, 0.22, (1.6613, 20.37)),
    (3.888, 0.025, None),
    (2.172, 0.479, (1.713, 53.94)),
    (13.372, 0.327, None),  # 5
    (11.603, 0.21, (1.6397, 23.53)),
    (5.502, 0.294, None),
    (-3.293, 0.367, (1.6397, 23.53)),
    (-4.009, 0.253, None),
    (-2.861, 0.826, (1.5352, 56.09)),  # 10
    (-1.069, 0.03, None),
    (6.288, 0.458, (1.5352, 56.09)),
    (4.283, 0.05, None),
    (2.38, 0.32, (1.6713, 19.24)),
    (1.103, 0.847, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.41447, -1.956e-02, -2.4133e-02, -3.626e-03, -6.6197e-02, 5.4407e-02, 9.0225e-03, -1.7829e-02),
    3: (0.085807, 5.3082e-02, -9.3452e-02, -1.6579e-02, -4.281e-02, -4.1328e-02, 1.2528e-01, -5.2902e-02),
    4: (1.3797, 4.8483e-02, -5.4931e-02, 7.841e-02, -5.6328e-02, -6.0749e-02, 1.3867e-01, -6.3454e-02),
    5: (1.6256, -5.1778e-02, 7.3611e-02, -4.9222e-02, 1.9924e-01, -3.5847e-02, -1.9832e-01, 1.3405e-01),
    6: (0.0, -9.4034e-02, -5.2001e-02, 8.7918e-02, -1.4182e-03, 7.3493e-05, 0.0, 0.0),
    7: (0.0, -7.2004e-03, 1.462e-03, -4.6197e-04, -2.3263e-03, -5.9389e-05, 0.0, 0.0),
    8: (1.2231, -2.4155e-02, 4.9049e-02, 1.3661e-02, -2.0828e-02, -2.0673e-03, 4.092e-03, 3.7114e-04),
    9: (-0.0029922, -5.922e-02, 4.4279e-02, -8.492e-03, 9.0704e-03, 1.7856e-03, -7.5912e-05, -6.3036e-05),
    10: (-0.53747, 1.4141e-02, 2.3472e-02, 1.7228e-03, -1.7209e-03, -4.842e-04, 1.5776e-04, -2.5541e-06),
    11: (-3.608, -4.7799e-02, 4.0967e-02, -5.3377e-03, -3.8409e-04, 1.6664e-05, 4.7605e-06, 2.3371e-07),
    12: (0.0, -1.069e-02, -8.0071e-05, -1.4473e-04, -4.3511e-05, -9.3843e-06, 2.0513e-06, 7.0192e-08),
    13: (0.53186, -1.3012e-02, -3.3211e-03, 2.4158e-04, -7.2732e-05, 1.9821e-06, 5.9996e-07, -4.768e-09),
    14: (-4.5457, -3.2534e-02, 4.4204e-03, -3.0649e-04, 4.7218e-06, 2.9863e-06, -1.3366e-07, -2.144e-08),
    15: (-5.0821, -2.687e-02, 3.4318e-03, 3.1037e-05, -1.753e-05, -1.0016e-06, -1.8116e-08, 1.0837e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
