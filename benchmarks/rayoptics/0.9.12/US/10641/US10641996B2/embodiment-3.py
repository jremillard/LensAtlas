"""US10641996B2/embodiment-3: miniature camera lens, 6 elements, 4.262 mm, f/1.82. RayOptics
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
EPD = 4.262 / 1.82
HALF_FIELD = 37.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.4, None),  # 1: stop
    (1.63757, 0.595, (1.5441, 56.04)),
    (4.15668, 0.039, None),
    (4.38406, 0.235, (1.6614, 20.41)),
    (2.55654, 0.282, None),  # 5
    (3.07508, 0.441, (1.5441, 56.04)),
    (7.27057, 0.464, None),
    (4.15958, 0.287, (1.6398, 23.27)),
    (3.66436, 0.386, None),
    (6.83702, 0.566, (1.5441, 56.04)),  # 10
    (-4.28035, 0.226, None),
    (10.4412, 0.367, (1.5441, 56.04)),
    (1.42705, 0.35, None),
    (0.0, 0.3, (1.5168, 64.17)),
    (0.0, 0.387, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0070126, -8.1439e-03, 2.8159e-02, -7.6472e-02, 9.5502e-02, -6.6254e-02, 1.9086e-02, -2.649e-03, 0.0, 0.0),
    3: (-0.74194, -1.1728e-01, 2.7345e-01, -4.0284e-01, 2.9129e-01, -9.5365e-02, 4.512e-03, 2.2119e-03, 0.0, 0.0),
    4: (-1.1608, -1.7661e-01, 4.2346e-01, -5.5706e-01, 3.9241e-01, -1.0041e-01, -1.2929e-02, 7.2641e-03, 0.0, 0.0),
    5: (0.40591, -1.1549e-01, 3.2312e-01, -4.5718e-01, 4.3911e-01, -2.526e-01, 1.1125e-01, -2.853e-02, 0.0, 0.0),
    6: (0.019904, -6.4129e-02, 3.6747e-02, 3.3107e-02, -2.8092e-01, 4.5766e-01, -3.2528e-01, 9.0532e-02, 0.0, 0.0),
    7: (-10.425, -5.9844e-02, 4.5817e-03, 8.6609e-02, -3.224e-01, 4.1918e-01, -2.61e-01, 6.5242e-02, 0.0, 0.0),
    8: (-1.6736, -1.4568e-01, 1.0422e-02, 1.567e-01, -3.5272e-01, 3.3448e-01, -1.6448e-01, 3.2738e-02, 0.0, 0.0),
    9: (-0.1176, -1.6957e-01, 7.7561e-02, -3.9747e-02, 1.1292e-02, -7.9351e-03, 5.9298e-03, -1.2163e-03, 0.0, 0.0),
    10: (6.7504, -2.9036e-03, -4.4045e-02, -9.7755e-03, 2.652e-02, -2.2877e-02, 6.6684e-03, 4.3169e-04, -3.9579e-04, 3.2796e-05),
    11: (-42.834, 5.4355e-02, -4.3147e-02, 2.6446e-02, -2.1743e-02, 1.0858e-02, -3.0671e-03, 5.1467e-04, -4.9426e-05, 2.1096e-06),
    12: (0.04886, -3.0539e-01, 1.9837e-01, -7.7611e-02, 2.1679e-02, -4.5055e-03, 7.1936e-04, -8.7643e-05, 7.1648e-06, -2.7841e-07),
    13: (-8.3977, -1.5011e-01, 8.468e-02, -3.3087e-02, 7.523e-03, -7.9072e-04, -1.7779e-05, 1.3217e-05, -1.2153e-06, 3.6925e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
