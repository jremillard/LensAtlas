"""US11815661B2/embodiment-9: miniature camera lens, 9 elements, 7.76 mm, f/1.89. RayOptics 0.9.12.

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
EPD = 7.76 / 1.89
HALF_FIELD = 41.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.89, None),  # 1: stop
    (2.818, 1.112, (1.545, 56.1)),
    (15.029, 0.035, None),
    (11.545, 0.315, (1.646, 21)),
    (5.374, 0.55, None),  # 5
    (19.497, 0.335, (1.686, 18.4)),
    (15.091, 0.116, None),
    (61.319, 0.457, (1.544, 56)),
    (124.058, 0.201, None),
    (32.558, 0.5, (1.544, 56)),  # 10
    (-12.146, 0.061, None),
    (-13.446, 0.425, (1.576, 31.7)),
    (44.453, -0.35, None),
    (0.0, 0.993, None),
    (8.995, 0.48, (1.571, 33.4)),  # 15
    (6.508, 0.185, None),
    (3.295, 0.652, (1.548, 51.8)),
    (8.656, 1.037, None),
    (-7.819, 0.738, (1.544, 56)),
    (5.779, 0.5, None),  # 20
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.435, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.40837, 1.6557e-03, 3.405e-03, -3.0648e-03, 1.8266e-03, -6.0805e-04, 1.078e-04, -8.0128e-06, 0.0, 0.0),
    3: (-37.104, -1.715e-02, 2.4618e-02, -1.5837e-02, 5.9073e-03, -1.2429e-03, 1.3415e-04, -5.9096e-06, 0.0, 0.0),
    4: (8.117, -2.2394e-02, 2.7449e-02, -1.6623e-02, 5.9302e-03, -1.0915e-03, 8.2468e-05, 0.0, 0.0, 0.0),
    5: (5.7066, -1.2144e-02, 1.1472e-02, -8.6097e-03, 4.0576e-03, -9.7322e-04, 9.8571e-05, 0.0, 0.0, 0.0),
    6: (-30.306, -1.8648e-02, 2.1229e-03, -2.6182e-03, 2.0651e-03, -5.6525e-04, 4.919e-05, 0.0, 0.0, 0.0),
    7: (21.463, -1.717e-02, 6.4392e-03, -9.5968e-03, 6.1306e-03, -1.5607e-03, 1.4614e-04, 0.0, 0.0, 0.0),
    8: (-99.0, 1.0875e-03, -5.2327e-03, 7.4106e-03, -1.1007e-02, 7.5722e-03, -2.6349e-03, 4.6369e-04, -3.2719e-05, 0.0),
    9: (-99.0, -1.0665e-03, -1.4663e-02, 1.4642e-02, -9.3433e-03, 3.3939e-03, -7.1782e-04, 8.825e-05, -4.935e-06, 0.0),
    10: (50.0, 1.043e-03, -1.6698e-02, 9.989e-04, 7.8335e-03, -6.2489e-03, 2.3308e-03, -4.6449e-04, 4.7684e-05, -1.9898e-06),
    11: (5.5679, 5.17e-02, -5.9484e-02, 2.8275e-02, -7.8653e-03, 1.4084e-03, -1.5891e-04, 1.0138e-05, -2.7591e-07, 0.0),
    12: (5.4136, 2.0432e-02, -3.4401e-02, 1.8028e-02, -5.0513e-03, 8.6999e-04, -9.3837e-05, 5.8542e-06, -1.6053e-07, 0.0),
    13: (0.000000000000020725, -2.76e-02, 2.8799e-03, 2.1896e-03, -1.3346e-03, 3.4503e-04, -4.7257e-05, 3.5376e-06, -1.3583e-07, 2.0656e-09),
    15: (-7.8436, -2.575e-04, -6.4853e-03, 2.2729e-03, -4.6996e-04, 3.6949e-05, 8.4259e-07, -2.5526e-07, 1.0701e-08, -1.0333e-10),
    16: (-35.834, -3.9249e-03, -7.0716e-03, 3.2889e-03, -8.0185e-04, 1.1096e-04, -8.8325e-06, 3.9502e-07, -9.0087e-09, 7.7678e-11),
    17: (-1.2274, -2.6396e-02, 2.0322e-03, -1.5163e-03, 5.5494e-04, -9.4614e-05, 8.6777e-06, -4.4148e-07, 1.1738e-08, -1.2717e-10),
    18: (-12.094, 7.8807e-03, -6.4433e-03, 1.0639e-03, -6.1278e-05, -3.2346e-06, 6.6282e-07, -3.8209e-08, 1.0057e-09, -1.034e-11),
    19: (-0.048253, -3.0201e-02, 6.634e-03, -9.1162e-04, 8.76e-05, -5.5904e-06, 2.3006e-07, -5.8744e-09, 8.4896e-11, -5.3255e-13),
    20: (-1.0016, -3.304e-02, 5.5915e-03, -6.2276e-04, 4.0461e-05, -1.3264e-06, 6.2154e-09, 9.594e-10, -2.776e-11, 2.4327e-13),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 15, 8: 17, 9: 19}  # number: front surface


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
