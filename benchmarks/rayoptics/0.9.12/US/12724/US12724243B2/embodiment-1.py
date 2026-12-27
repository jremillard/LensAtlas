"""US12724243B2/embodiment-1: miniature camera lens, 7 elements, 8.42 mm, f/1.65. RayOptics 0.9.12.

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
EPD = 8.42 / 1.65
HALF_FIELD = 42.125

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.113, None),  # 1: stop
    (3.415, 1.405, (1.4959, 81.65)),
    (9.648, 0.339, None),
    (9.027, 0.336, (1.67, 19.39)),
    (7.362, 0.55, None),  # 5
    (31.316, 0.353, (1.67, 19.39)),
    (14.641, 0.091, None),
    (17.371, 0.819, (1.5444, 55.82)),
    (-108.741, 0.839, None),
    (-8.185, 0.609, (1.5661, 37.71)),  # 10
    (31.147, 0.018, None),
    (2.454, 0.847, (1.5346, 55.69)),
    (7.802, 1.097, None),
    (4.896, 0.695, (1.5346, 55.69)),
    (2.354, 1.128, None),  # 15
    (0.0, 0.31, (1.5168, 64.17)),
    (0.0, 0.672, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (0.0016661, 2.9448e-03, -6.7107e-03, 7.2031e-03, -4.4399e-03, 1.6547e-03, -3.7992e-04, 5.245e-05, -3.993e-06, 1.2874e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.38723, -7.5598e-04, -6.1868e-03, 6.3383e-03, -3.922e-03, 1.5283e-03, -3.7467e-04, 5.5844e-05, -4.6141e-06, 1.6189e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-0.3347, -5.4136e-03, -4.1865e-03, 5.1857e-03, -2.9977e-03, 1.1334e-03, -2.6614e-04, 3.6364e-05, -2.5284e-06, 6.3534e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.2189, -1.2547e-03, -8.6291e-03, 1.2935e-02, -1.0516e-02, 5.4694e-03, -1.7917e-03, 3.5838e-04, -4.0105e-05, 1.9346e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (4.0598, -5.394e-03, 3.9616e-06, -2.9569e-03, 2.2434e-03, -9.6394e-04, 2.3414e-04, -2.7932e-05, 6.8988e-07, 1.0496e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-1.3465, -1.4923e-03, 5.0306e-05, -9.2893e-03, 9.7435e-03, -5.2524e-03, 1.6657e-03, -3.114e-04, 3.1724e-05, -1.354e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (2.538, 2.6011e-03, -1.1267e-02, 4.7118e-03, -6.0644e-04, -3.3853e-04, 1.9408e-04, -4.3536e-05, 4.6718e-06, -1.955e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (999.29, -1.2036e-03, -2.9147e-03, -5.3425e-04, 8.5348e-04, -3.5472e-04, 7.8796e-05, -9.8278e-06, 6.2574e-07, -1.504e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.2296, 2.6209e-02, -1.1349e-02, 6.4518e-04, 2.3318e-03, -1.5321e-03, 4.5932e-04, -5.8155e-05, -5.6954e-06, 3.6198e-06, -6.7957e-07, 7.139e-08, -4.4638e-09, 1.5564e-10, -2.3377e-12),
    11: (-1.1311, -3.3073e-02, -4.961e-04, 6.5172e-03, -3.6588e-03, 1.1243e-03, -2.2043e-04, 2.8258e-05, -2.2849e-06, 9.9743e-08, -3.2829e-10, -2.1154e-10, 1.1263e-11, -2.5144e-13, 2.1032e-15),
    12: (-6.3361, 4.8879e-03, -5.3507e-03, 1.7039e-03, -5.2519e-04, 1.15e-04, -1.6379e-05, 1.4757e-06, -7.9845e-08, 2.1953e-09, -5.5233e-12, -1.0887e-12, 4.7415e-15, 8.0028e-16, -1.3245e-17),
    13: (-0.45729, 3.1954e-02, -1.3715e-02, 2.8996e-03, -4.3372e-04, 4.6373e-05, -3.1841e-06, 7.1361e-08, 1.1284e-08, -1.4823e-09, 9.2105e-11, -3.4813e-12, 8.151e-14, -1.0932e-15, 6.4501e-18),
    14: (-0.98032, -5.9039e-02, 1.0295e-02, -1.2381e-03, 8.8635e-05, -3.5566e-07, -6.5153e-07, 7.4722e-08, -4.67e-09, 1.8905e-10, -5.1264e-12, 9.1385e-14, -9.996e-16, 5.6897e-18, -1.0269e-20),
    15: (-0.99908, -6.9075e-02, 1.6451e-02, -3.4017e-03, 5.5547e-04, -6.9006e-05, 6.3898e-06, -4.3583e-07, 2.1748e-08, -7.8814e-10, 2.046e-11, -3.7028e-13, 4.4347e-15, -3.1589e-17, 1.0135e-19),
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
