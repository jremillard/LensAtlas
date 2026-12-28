"""US10365461B2/embodiment-2: miniature camera lens, 7 elements, 3.875 mm, f/2.18. RayOptics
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
EPD = 3.875 / 2.18
HALF_FIELD = 37.415

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, None),  # 1: stop
    (-7.688, 0.23, (1.6613, 20.37)),
    (-15.374, 0.025, None),
    (2.054, 0.535, (1.5352, 56.09)),
    (-11.933, 0.473, None),  # 5
    (34.828, 0.22, (1.6397, 23.53)),
    (4.675, 0.14, None),
    (-18.387, 0.29, (1.8211, 24.06)),
    (-25.589, 0.504, None),
    (-1.986, 0.5, (1.8208, 42.71)),  # 10
    (-1.186, 0.03, None),
    (7.771, 0.57, (1.5352, 56.09)),
    (5.264, 0.05, None),
    (2.316, 0.284, (1.6713, 19.24)),
    (1.14, 0.941, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -3.9491e-03, 7.2634e-03, 3.5746e-03, -5.4906e-02, 4.3537e-02, -6.199e-03, 0.0),
    3: (0.0, 4.43e-02, -4.7571e-02, 1.7519e-02, -2.7208e-02, 9.0231e-03, 1.8672e-02, -1.2128e-02),
    4: (0.80469, 3.6274e-02, -8.1017e-02, 7.4373e-02, -4.1852e-02, -3.2047e-03, 1.394e-02, -6.8674e-03),
    5: (0.0, -4.4531e-02, 3.6767e-02, -1.7709e-02, 3.5754e-03, 1.0006e-02, -8.2251e-03, -3.5433e-03),
    6: (0.0, -1.1071e-01, -4.5163e-02, 5.6782e-02, -2.0237e-03, 2.1363e-03, -2.4863e-03, -5.5841e-04),
    7: (0.0, -2.3289e-02, -1.9108e-03, 1.4913e-02, -7.3005e-03, -8.7538e-03, 1.6229e-03, 6.4676e-04),
    8: (0.0, -1.5786e-02, 5.3552e-02, 5.886e-03, -2.136e-02, 3.6608e-03, -3.3719e-04, 0.0),
    9: (0.0, -5.9091e-02, 3.6672e-02, -8.9496e-03, 1.1181e-02, -3.1098e-04, 0.0, 0.0),
    10: (-0.0065259, 2.8285e-02, 1.6043e-02, -3.6893e-03, -3.5342e-04, 1.6413e-04, 0.0, 0.0),
    11: (-3.4369, -6.0974e-02, 4.2055e-02, -3.7914e-03, -4.2195e-04, -1.9146e-04, -3.9276e-05, 0.0),
    12: (5.3906, 1.8958e-04, -1.173e-03, -6.145e-05, 1.4193e-05, 0.0, 0.0, 0.0),
    13: (-1.9334, -1.2867e-02, -1.0888e-03, 1.9033e-04, -9.2312e-05, 7.9885e-06, 1.8286e-06, -2.0856e-07),
    14: (-4.1896, -4.1511e-02, 4.484e-03, -2.0954e-04, 1.9072e-05, 2.2817e-06, -2.3588e-07, -4.2284e-08),
    15: (-4.9481, -3.1621e-02, 3.7375e-03, -1.9557e-05, -1.5915e-05, 3.894e-07, 5.3951e-08, -1.3554e-08),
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
