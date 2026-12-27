"""US9557534B1/embodiment-7: wide-angle lens, 6 elements, 3.67 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.67 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.967, 0.564, (1.514, 56.8)),  # 1
    (1.609, 1.816, None),
    (-96.218, 1.733, (1.639, 23.5)),
    (89.18, 0.284, None),
    (0.0, -0.141, None),  # 5: stop
    (2.075, 1.307, (1.544, 55.9)),
    (-2.434, 0.104, None),
    (127.026, 0.333, (1.639, 23.5)),
    (2.407, 0.576, None),
    (333.926, 0.853, (1.544, 55.9)),  # 10
    (-3.382, 1.384, None),
    (-4.218, 0.734, (1.544, 55.9)),
    (8.273, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.232, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.37555, -6.0623e-03, -8.2407e-04, 5.2868e-05, 6.3975e-08, 0.0, 0.0, 0.0),
    2: (-0.73758, 5.3221e-03, -1.6332e-03, 4.2464e-04, -2.3458e-05, -2.9359e-05, 0.0, 0.0),
    3: (-90.0, -8.3103e-03, -3.8337e-04, -1.3606e-03, 2.7192e-04, -4.8561e-06, 0.0, 0.0),
    4: (90.0, -3.8363e-02, 2.5511e-02, -1.3907e-02, 4.5655e-03, -8.3979e-05, 0.0, 0.0),
    6: (-1.7584, -1.2807e-02, 3.5884e-02, -2.8443e-02, 1.4254e-02, -3.3714e-03, 0.0, 0.0),
    7: (-0.95627, 3.2743e-02, -2.4595e-02, 2.0389e-03, 1.3745e-03, -4.3745e-04, 0.0, 0.0),
    8: (90.0, -1.3462e-01, 1.1078e-01, -1.3091e-01, 9.0779e-02, -3.8213e-02, 7.5595e-03, 0.0),
    9: (-14.154, -3.7487e-02, 4.6688e-02, -3.69e-02, 2.0543e-02, -6.7242e-03, 1.0546e-03, 0.0),
    10: (-84.057, -3.5921e-02, 1.2054e-02, -8.8234e-03, 3.046e-03, -3.4352e-04, -3.4722e-05, 0.0),
    11: (2.1494, -2.0335e-02, 1.1999e-02, -1.1353e-02, 6.6422e-03, -2.0892e-03, 3.0521e-04, 0.0),
    12: (0.85455, -5.5682e-02, 5.2096e-03, 1.3181e-03, -7.1679e-04, 2.2796e-04, -3.1358e-05, 1.5042e-06),
    13: (-57.47, -4.1161e-03, -6.5013e-03, 2.63e-03, -5.8095e-04, 7.1737e-05, -4.6588e-06, 1.2516e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
