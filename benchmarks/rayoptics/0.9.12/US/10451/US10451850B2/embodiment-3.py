"""US10451850B2/embodiment-3: miniature camera lens, 7 elements, 3.808 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 3.808 / 2.3
HALF_FIELD = 38.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.04, None),  # 1: stop
    (5.729, 0.2, (1.6713, 19.24)),
    (4.581, 0.19, None),
    (2.771, 0.403, (1.5445, 55.99)),
    (-6.972, 0.03, None),  # 5
    (3.296, 0.212, (1.7174, 29.5)),
    (2.726, 0.507, None),
    (12.208, 0.508, (1.6713, 19.24)),
    (3.831, 0.108, None),
    (-12.139, 1.314, (1.5388, 56.07)),  # 10
    (-0.925, 0.02, None),
    (19.054, 0.2, (1.5388, 56.07)),
    (5.908, 0.462, None),
    (5.227, 0.2, (1.8042, 46.5)),
    (1.087, 0.436, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -4.7932e-02, 5.5927e-02, -4.6144e-02, 1.3983e-02, -5.876e-02, 7.7907e-02, -2.5202e-02),
    3: (22.253, -8.6706e-02, 6.0486e-02, 1.2069e-02, -2.2944e-01, 9.8875e-02, 1.8012e-01, -1.9158e-01),
    4: (-11.482, 1.5526e-02, -1.9323e-02, -5.5003e-03, -1.0085e-01, -9.9852e-02, 2.0899e-01, -1.5953e-01),
    5: (-18.773, -6.5584e-02, -5.1666e-02, 9.2467e-02, -1.9818e-01, 1.6996e-02, 1.3505e-01, -9.3104e-02),
    6: (0.0, -4.7897e-02, -5.4691e-02, 8.7161e-02, -5.9116e-02, -8.4573e-03, 7.2645e-02, -3.5841e-02),
    7: (0.0, -6.6822e-02, -5.3141e-02, 6.0568e-02, -2.3673e-02, -3.6414e-02, 4.407e-02, -1.3509e-02),
    8: (-228.79, -1.1986e-01, -1.5251e-02, -2.2997e-02, 2.7573e-02, 1.7564e-02, -2.8479e-02, 7.0639e-03),
    9: (5.3868, -1.0489e-01, 2.7005e-03, 3.0457e-03, 6.7509e-04, 1.8528e-03, -1.0108e-03, 1.3664e-04),
    10: (33.351, 7.1654e-04, 2.2109e-02, -8.5742e-03, 2.0338e-04, 1.1251e-03, 7.4636e-05, -1.7458e-04),
    11: (-3.2222, -6.5352e-02, 3.3678e-02, -3.7243e-04, -3.7441e-04, -9.195e-05, -2.8208e-05, 5.9429e-06),
    12: (88.547, -1.8128e-02, -2.0902e-03, -4.5537e-04, -2.5676e-04, 2.1787e-05, 9.9164e-06, 9.6007e-07),
    13: (-28.49, -1.799e-02, -1.7066e-03, -1.8042e-04, 1.185e-05, 4.2829e-06, 1.0326e-06, 2.131e-07),
    14: (-129.08, -2.9987e-02, 1.5256e-03, 2.3279e-04, 1.2326e-05, -8.7553e-07, -3.1544e-07, -5.9025e-08),
    15: (-7.6845, -3.0306e-02, 3.6854e-03, -3.0156e-04, 3.8696e-06, 1.0204e-06, 1.9244e-07, -3.2145e-08),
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
