"""US12085695B2/embodiment-7: miniature camera lens, 10 elements, 8.73 mm, f/1.95. RayOptics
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
EPD = 8.73 / 1.95
HALF_FIELD = 43.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.657, None),  # 1: stop
    (3.4394, 0.595, (1.545, 56.1)),
    (5.0209, 0.055, None),
    (5.0015, 0.742, (1.544, 56)),
    (10.686, 0.05, None),  # 5
    (10.2182, 0.31, (1.686, 18.4)),
    (6.3163, 0.206, None),
    (7.0365, 0.486, (1.544, 56)),
    (15.1376, 0.594, None),
    (-22.5923, 0.49, (1.544, 56)),  # 10
    (-9.2818, 0.05, None),
    (-11.5552, 0.36, (1.686, 18.4)),
    (-25.0529, 0.68, None),
    (13.9403, 0.44, (1.66, 20.4)),
    (8.8976, 0.596, None),  # 15
    (6.6641, 0.735, (1.686, 18.4)),
    (7.5354, -1.52, None),
    (0.0, 1.6, None),
    (6.3354, 0.648, (1.566, 37.4)),
    (9.1808, 0.97, None),  # 20
    (-15.3043, 0.751, (1.566, 37.4)),
    (6.602, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.333, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (-1.32247, 2.131142e-03, 9.58675e-04, -8.907957e-04, 3.258332e-04, -5.62225e-05, 2.919193e-06, 1.911847e-08, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-2.20114, -5.457443e-03, 1.382269e-02, -1.230915e-02, 5.563312e-03, -1.238552e-03, 1.257367e-04, -4.531187e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.76922, -5.131432e-03, 1.435621e-02, -1.319485e-02, 6.166086e-03, -1.468503e-03, 1.693468e-04, -7.498732e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-98.8914, -7.409284e-03, 2.111515e-02, -2.186584e-02, 1.066278e-02, -2.787053e-03, 3.790111e-04, -2.091148e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-74.5816, -1.099455e-02, 2.554586e-02, -2.208361e-02, 1.040695e-02, -2.651452e-03, 3.513974e-04, -1.910003e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.07413, -1.232973e-02, 1.258849e-02, -7.723156e-03, 3.199133e-03, -6.76499e-04, 7.333921e-05, -3.448948e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (7.4247, -1.342757e-02, 3.223563e-03, -2.525218e-03, 9.165037e-04, -8.148573e-05, -6.466006e-06, 1.165106e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (5.39041, -2.057245e-03, -8.766859e-04, 4.735419e-04, -4.074349e-04, 2.228426e-04, -5.015298e-05, 3.951906e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (89.3881, -7.395165e-03, 1.802069e-03, -1.46539e-03, 6.226547e-04, -2.406186e-04, 7.106924e-05, -1.312091e-05, 8.775616e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (11.7604, 5.47452e-03, -3.035062e-02, 4.343481e-02, -3.457959e-02, 1.662179e-02, -4.963361e-03, 9.021294e-04, -9.16295e-05, 3.998799e-06, 0.0, 0.0, 0.0, 0.0),
    12: (2.68603, 8.827925e-03, -3.500701e-02, 4.112341e-02, -2.950987e-02, 1.313166e-02, -3.65013e-03, 6.150486e-04, -5.714453e-05, 2.232669e-06, 0.0, 0.0, 0.0, 0.0),
    13: (86.8365, 3.162373e-03, -1.36735e-02, 1.078051e-02, -5.913167e-03, 2.124234e-03, -4.881565e-04, 6.865918e-05, -5.31658e-06, 1.722084e-07, 0.0, 0.0, 0.0, 0.0),
    14: (9.06548, -1.405573e-02, -1.201882e-03, 3.567081e-03, -2.790454e-03, 1.189035e-03, -3.258829e-04, 5.808066e-05, -6.494911e-06, 4.122067e-07, -1.123291e-08, 0.0, 0.0, 0.0),
    15: (1.02712, -2.969511e-02, 7.072629e-03, -1.618125e-03, 1.806612e-04, -3.12773e-06, -2.810407e-06, 5.568178e-07, -4.716688e-08, 1.729835e-09, -1.89239e-11, 0.0, 0.0, 0.0),
    16: (-17.1935, -1.311496e-02, 2.020988e-03, -1.187076e-03, 8.402726e-05, 1.39061e-04, -6.601404e-05, 1.449077e-05, -1.794092e-06, 1.279075e-07, -4.895185e-09, 7.785383e-11, 0.0, 0.0),
    17: (-30.6078, -2.246572e-02, 1.211077e-02, -6.266142e-03, 1.945224e-03, -3.885467e-04, 5.162573e-05, -4.597011e-06, 2.707771e-07, -1.012179e-08, 2.176186e-10, -2.051703e-12, 0.0, 0.0),
    19: (-1.55206, -4.348581e-02, 1.294548e-02, -3.732047e-03, 8.877374e-04, -1.538232e-04, 1.820612e-05, -1.451948e-06, 7.780685e-08, -2.76138e-09, 6.224116e-11, -8.067764e-13, 4.578248e-15, 0.0),
    20: (-0.45593, -1.817492e-02, -8.276637e-04, 1.801337e-03, -5.222836e-04, 8.394072e-05, -8.916987e-06, 6.642306e-07, -3.536285e-08, 1.340124e-09, -3.525008e-11, 6.095323e-13, -6.198988e-15, 2.791381e-17),
    21: (2.74692, -3.169393e-02, 4.960856e-03, -2.030431e-04, -2.298156e-05, 3.453817e-06, -1.991184e-07, 5.633228e-09, -3.31119e-11, -3.192728e-12, 1.207365e-13, -2.090248e-15, 1.892923e-17, -7.271184e-20),
    22: (-1.02561, -3.20602e-02, 6.456382e-03, -1.026475e-03, 1.275253e-04, -1.223796e-05, 8.823822e-07, -4.678566e-08, 1.79725e-09, -4.916972e-11, 9.310332e-13, -1.157374e-14, 8.485985e-17, -2.778722e-19),
}  # fmt: skip

ELEMENTS = {
    1: 2,
    2: 4,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 14,
    8: 16,
    9: 19,
    10: 21,
}  # number: front surface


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
