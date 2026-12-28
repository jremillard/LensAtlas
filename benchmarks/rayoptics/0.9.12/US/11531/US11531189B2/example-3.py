"""US11531189B2/example-3: wide-angle lens, 8 elements, 4.31 mm, f/2.35. RayOptics 0.9.12.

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
EPD = 4.31 / 2.35
HALF_FIELD = 48.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1199, None),  # 1: stop
    (2.9106, 0.2814, (1.55, 56.11)),
    (4.4396, 0.0822, None),
    (2.7694, 0.2, (1.67, 20.4)),
    (2.2844, 0.196, None),  # 5
    (62.1565, 0.5793, (1.76, 45.6)),
    (-2.0602, 0.025, None),
    (5.5243, 0.2, (1.67, 20.4)),
    (2.6984, 0.8369, None),
    (-2.0173, 0.1979, (1.55, 56.11)),  # 10
    (-2.6922, 0.1885, None),
    (-1.342, 0.4581, (1.55, 56.11)),
    (-0.9778, 0.0854, None),
    (-1250.0, 0.8421, (1.64, 25.92)),
    (3.9078, 0.4815, None),  # 15
    (-9.8104, 0.5419, (1.55, 23.84)),
    (8.7133, 0.5236, None),
    (0.0, 0.11, (1.52, 64.17)),
    (0.0, 0.1202, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (3.7439, -4.9453e-02, 1.0835e-01, -8.6443e-01, 3.3474e+00, -8.0281e+00, 1.1961e+01, -1.075e+01, 5.3169e+00, -1.107e+00),
    3: (-21.6835, -1.0766e-02, -9.295e-02, 8.0326e-01, -3.8524e+00, 1.0746e+01, -1.807e+01, 1.7989e+01, -9.6824e+00, 2.1446e+00),
    4: (-2.5442, -1.1103e-01, 2.2992e-02, -1.3389e-01, 4.9935e-01, -2.0008e+00, 5.0281e+00, -7.2459e+00, 5.4807e+00, -1.7022e+00),
    5: (0.9292, -1.0136e-01, -2.0777e-02, 1.4712e-01, -7.3606e-01, 1.8114e+00, -2.6128e+00, 2.2072e+00, -1.0125e+00, 1.9157e-01),
    6: (60.6255, -1.9834e-02, 2.3644e-02, -1.1219e-01, 2.5704e-01, -3.3735e-01, 2.0219e-01, 3.2342e-02, -9.3659e-02, 2.9603e-02),
    7: (-0.0962, -4.0014e-02, 2.335e-01, -8.4432e-01, 1.6519e+00, -2.1459e+00, 1.919e+00, -1.1411e+00, 4.0613e-01, -6.4427e-02),
    8: (14.3792, -1.9771e-01, 5.3781e-01, -1.3577e+00, 2.1722e+00, -2.337e+00, 1.6965e+00, -7.8619e-01, 2.074e-01, -2.353e-02),
    9: (-0.3514, -1.8523e-01, 3.0885e-01, -4.7836e-01, 4.5628e-01, -2.3119e-01, 1.6443e-02, 5.2418e-02, -2.8469e-02, 4.8904e-03),
    10: (0.1641, -2.7311e-01, 4.6339e-01, -8.1992e-01, 1.3328e+00, -1.366e+00, 8.8257e-01, -3.6532e-01, 9.0496e-02, -1.0256e-02),
    11: (-0.1822, -1.9305e-01, 3.7397e-01, -5.7205e-01, 5.698e-01, -2.9867e-01, 6.9309e-02, 8.4797e-04, -3.3136e-03, 4.3054e-04),
    12: (-0.9724, 1.5034e-01, 6.0481e-02, -2.991e-01, 3.7384e-01, -2.5671e-01, 1.0842e-01, -2.8151e-02, 4.0984e-03, -2.5365e-04),
    13: (-1.3027, 1.4876e-01, -1.3843e-01, 1.2493e-01, -5.1036e-02, -1.54e-03, 9.9316e-03, -4.0082e-03, 6.9574e-04, -4.6367e-05),
    14: (-99.0, -4.0588e-03, -6.6809e-02, 8.6492e-02, -5.9051e-02, 2.4868e-02, -6.6953e-03, 1.1217e-03, -1.0639e-04, 4.3553e-06),
    15: (-58.5492, -2.1167e-02, 2.3467e-03, 2.3495e-03, -1.3621e-03, 3.5534e-04, -5.4608e-05, 5.0662e-06, -2.6239e-07, 5.8164e-09),
    16: (1.8401, -8.8333e-04, 1.2874e-03, -1.9145e-04, -3.3018e-05, 1.3395e-05, -1.6672e-06, 1.017e-07, -3.1006e-09, 3.79e-11),
    17: (0.7292, -2.2768e-02, 4.12e-03, -1.9431e-04, -1.1354e-04, 2.4842e-05, -2.301e-06, 1.1319e-07, -2.9245e-09, 3.1607e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
