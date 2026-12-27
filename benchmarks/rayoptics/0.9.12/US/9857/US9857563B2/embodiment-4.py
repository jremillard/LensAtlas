"""US9857563B2/embodiment-4: miniature camera lens, 6 elements, 6.04 mm, f/2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.04 / 2.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.538, None),  # 1
    (1.402, 0.95, (1.544, 55.9)),
    (-10.417, 0.068, None),
    (-3.159, 0.22, (1.66, 20.4)),
    (-11.349, 0.205, None),  # 5: stop
    (-79.372, 0.274, (1.639, 23.5)),
    (3.577, 0.317, None),
    (-29.987, 0.296, (1.66, 20.4)),
    (-5.791, 0.04, None),
    (-4.597, 0.24, (1.544, 55.9)),  # 10
    (50948.077, 1.193, None),
    (-3.453, 0.762, (1.544, 55.9)),
    (-16.596, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.22, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.26457, 9.3476e-03, -3.5431e-03, 1.9851e-02, -2.0895e-02, 8.8661e-03, 0.0, 0.0),
    3: (47.747, 2.1279e-01, -5.043e-01, 6.6589e-01, -4.0011e-01, 8.036e-02, 0.0, 0.0),
    4: (-90.0, 2.2047e-01, -4.481e-01, 6.1627e-01, -2.2708e-01, -1.45e-01, 5.8793e-02, 0.0),
    5: (15.289, 5.0024e-01, -1.462e+00, 4.5079e+00, -8.3816e+00, 9.7058e+00, -4.9947e+00, 0.0),
    6: (24.03, 3.6323e-02, -6.346e-01, 2.7155e+00, -4.2966e+00, 2.8678e+00, 1.1037e+00, -1.9722e+00),
    7: (-10.968, -7.9371e-02, -5.5805e-01, 2.6966e+00, -6.7198e+00, 1.0992e+01, -1.0589e+01, 4.7382e+00),
    8: (-61.906, -1.0285e-01, -6.9297e-01, -4.0509e-02, 2.1208e+00, -5.1283e+00, 5.824e+00, -1.8045e+00),
    9: (-88.802, -5.2138e-01, 2.1611e+00, -8.8605e+00, 1.8645e+01, -2.1161e+01, 1.2487e+01, -2.915e+00),
    10: (21.0, -7.4742e-01, 4.1361e+00, -1.2287e+01, 2.1316e+01, -2.0966e+01, 1.0563e+01, -2.0395e+00),
    11: (76.378, -2.2669e-01, 1.1924e+00, -2.3389e+00, 2.539e+00, -1.6292e+00, 5.7743e-01, -8.7253e-02),
    12: (-40.573, -2.3017e-01, 2.5368e-01, -1.5875e-01, 6.0433e-02, -1.3634e-02, 1.6882e-03, -8.8511e-05),
    13: (-35.331, -1.6305e-01, 1.0135e-01, -3.4598e-02, 4.6459e-03, 3.7914e-04, -2.0255e-04, 1.9772e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
