"""US11372215B2/embodiment-3: miniature camera lens, 7 elements, 6.287 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 6.287 / 2.1
HALF_FIELD = 41.505

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.62, None),  # 1: stop
    (2.13363, 0.837, (1.4565, 90.27)),
    (8.23688, 0.1, None),
    (5.48414, 0.3, (1.661, 20.53)),
    (4.66097, 0.516, None),  # 5
    (-21.13352, 0.338, (1.661, 20.53)),
    (-19.22667, 0.03, None),
    (140.73514, 0.368, (1.5444, 55.82)),
    (163.028, 0.49, None),
    (30.07922, 0.432, (1.67, 19.39)),  # 10
    (23.28174, 0.53, None),
    (6.43051, 0.907, (1.5444, 55.82)),
    (13.81082, 0.536, None),
    (7.27145, 0.737, (1.5346, 55.7)),
    (2.22544, 0.55, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.302, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.60883, -2.0529e-02, 4.8328e-02, -1.0009e-01, 1.197e-01, -9.1498e-02, 4.4939e-02, -1.3754e-02, 2.3624e-03, -1.6942e-04),
    3: (0.0, -3.1864e-03, -1.8789e-02, 8.0474e-02, -1.6678e-01, 2.1389e-01, -1.6941e-01, 8.0681e-02, -2.1138e-02, 2.357e-03),
    4: (0.0, -2.1563e-02, 3.7293e-02, -9.1788e-02, 1.3884e-01, -1.2097e-01, 6.0284e-02, -1.5869e-02, 1.7792e-03, -2.831e-05),
    5: (0.47568, -7.1072e-03, 6.248e-03, -5.138e-02, 1.3175e-01, -1.7846e-01, 1.4478e-01, -7.1911e-02, 2.0673e-02, -2.6616e-03),
    6: (0.0, 1.0172e-02, -1.5432e-01, 4.4754e-01, -8.5684e-01, 1.0645e+00, -8.5383e-01, 4.2565e-01, -1.193e-01, 1.433e-02),
    7: (0.0, 1.03e-01, -2.8865e-01, 3.313e-01, -1.5125e-01, -7.5437e-02, 1.3862e-01, -7.6406e-02, 1.9816e-02, -2.0421e-03),
    8: (0.0, 1.6386e-01, -4.3358e-01, 6.2918e-01, -5.7984e-01, 3.4862e-01, -1.3652e-01, 3.3815e-02, -4.8605e-03, 3.1243e-04),
    9: (0.0, 1.6714e-02, -2.9199e-02, 3.9158e-03, 2.5094e-02, -2.8104e-02, 1.4729e-02, -4.2436e-03, 6.4645e-04, -4.0796e-05),
    10: (0.0, 1.6866e-02, -5.9365e-02, 5.3526e-02, -3.2821e-02, 1.1653e-02, -1.926e-03, -6.8662e-05, 7.0058e-05, -6.8523e-06),
    11: (0.0, 2.28e-02, -6.0379e-02, 5.1157e-02, -2.8309e-02, 1.0247e-02, -2.4034e-03, 3.5149e-04, -2.9003e-05, 1.0265e-06),
    12: (0.0, 2.6822e-02, -3.7632e-02, 1.6179e-02, -4.3937e-03, 7.7711e-04, -8.7908e-05, 6.1336e-06, -2.4091e-07, 4.0793e-09),
    13: (0.0, 4.6096e-02, -2.9945e-02, 8.722e-03, -1.6329e-03, 1.9746e-04, -1.4809e-05, 6.4406e-07, -1.4105e-08, 1.0467e-10),
    14: (0.0, -5.326e-02, 1.5295e-02, -4.2578e-03, 7.9409e-04, -8.9545e-05, 6.1307e-06, -2.5099e-07, 5.6752e-09, -5.4727e-11),
    15: (-6.7113, -3.034e-02, 7.7778e-03, -1.7254e-03, 2.5765e-04, -2.4389e-05, 1.4486e-06, -5.2589e-08, 1.0711e-09, -9.4036e-12),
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
