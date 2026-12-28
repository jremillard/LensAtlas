"""USRE46710E/embodiment-8: miniature camera lens, 7 elements, 5.25 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.25 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (2.60231, 0.26, (1.64, 23.3)),
    (2.00668, 0.106, None),
    (2.2015, 0.99, (1.535, 56.3)),
    (-11.1463, 0.346, None),  # 5
    (-4.7228, 0.321, (1.64, 23.3)),
    (-48.5491, 0.414, None),
    (4.9338, 0.484, (1.544, 55.9)),
    (29.6736, 0.446, None),
    (-1.9698, 0.325, (1.64, 23.3)),  # 10
    (-2.31571, 0.05, None),
    (20.0141, 0.602, (1.535, 56.3)),
    (-2.15416, 0.28, None),
    (-10.6763, 0.815, (1.535, 56.3)),
    (1.65762, 0.8, None),  # 15
    (0.0, 0.2, (1.516, 64.1)),
    (0.0, 0.452, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-6.87197, 5.76444e-03, 6.77836e-03, -5.79508e-03, 6.3462e-04, 2.80938e-04, 0.0),
    3: (-7.05125, 6.82854e-03, 7.44529e-03, -7.97931e-03, 2.88554e-03, -3.6543e-04, 0.0),
    4: (-4.21527, -1.88124e-02, 3.15585e-02, -2.97162e-02, 1.07777e-02, 4.04056e-04, -1.51237e-03),
    5: (-1.0, -3.45663e-02, -8.80378e-03, 8.07313e-03, -1.03488e-02, 5.76922e-03, -1.38569e-03),
    6: (-15.0316, -8.58122e-02, 4.5472e-02, -2.90295e-02, 1.67409e-02, -5.10758e-03, 7.12025e-04),
    7: (-20.0, -6.16598e-02, 3.37248e-02, -1.34429e-02, 4.19445e-03, -9.36374e-04, 1.36346e-04),
    8: (-1.0, -3.80057e-02, -1.18302e-02, 2.8834e-03, -9.37494e-04, -3.00913e-04, 1.17673e-04),
    9: (-20.0, -1.07876e-03, -2.20889e-02, 3.73994e-03, 6.00516e-05, -1.46197e-06, -1.99974e-05),
    10: (-1.68151, 1.08364e-01, -8.35851e-02, 4.22824e-02, -1.5397e-02, 3.52483e-03, -3.71131e-04),
    11: (-3.54191, 3.49958e-02, -2.8355e-02, 1.24576e-02, -3.97761e-03, 7.97191e-04, -6.506e-05),
    12: (-1.0, -3.35904e-02, 1.34242e-02, -3.19153e-03, 3.46155e-04, -7.73141e-07, -2.53248e-06),
    13: (-8.3818, -7.29355e-03, -3.61728e-05, 3.98074e-03, -1.30863e-03, 1.64216e-04, -7.50878e-06),
    14: (-10.0, -2.91808e-02, 2.57097e-03, 2.85784e-05, 3.07096e-05, 4.61581e-07, -4.8754e-07),
    15: (-3.97864, -1.83533e-02, 2.64594e-03, -3.47795e-04, 2.8319e-05, -1.4272e-06, 3.16084e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
