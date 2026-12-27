"""US10539760B2/embodiment-6: wide-angle lens, 7 elements, 2.96 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.96 / 1.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-118.814, 0.737, (1.545, 56.1)),  # 1
    (2.349, 1.657, None),
    (-36.143, 1.283, (1.639, 23.5)),
    (5.513, 0.09, None),
    (5.501, 1.942, (1.66, 20.4)),  # 5
    (-9.829, 0.065, None),
    (0.0, 0.169, None),  # 7: stop
    (2.537, 1.59, (1.544, 56)),
    (-7.965, 0.02, (1.485, 53.2)),
    (-5.027, 0.602, (1.639, 23.5)),  # 10
    (6.412, 1.209, None),
    (7.77, 1.702, (1.534, 55.9)),
    (-4.784, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 2.448, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (32.814, 1.2622e-04, 1.804e-04, -1.2907e-05, 0.0, 0.0),
    2: (-0.00064179, -1.1513e-02, 3.0621e-03, -3.349e-04, 0.0, 0.0),
    3: (8.0305, -2.8141e-02, 6.6355e-03, -1.7051e-03, 3.0612e-04, -2.8241e-05),
    4: (-2.3267, -2.9287e-02, 7.0167e-03, -1.7674e-03, 3.1544e-04, -2.9139e-05),
    5: (0.027962, 2.2999e-05, -1.1158e-05, -5.3831e-05, 0.0, 0.0),
    6: (1.2783, -1.5066e-04, -1.583e-05, -4.7666e-05, 0.0, 0.0),
    8: (-0.15199, -7.6174e-04, -1.066e-02, 5.6135e-03, -1.2646e-03, 9.158e-05),
    9: (10.558, -4.2555e-02, 8.522e-03, -2.0833e-03, 1.1067e-03, -1.1908e-04),
    10: (3.7637, 9.3977e-03, -6.9213e-03, -1.1304e-03, 1.0555e-03, -7.649e-05),
    11: (-44.122, 3.9076e-02, -1.308e-02, 3.791e-03, -7.5305e-04, 6.7132e-05),
    12: (-1.5863, 8.3544e-03, -3.297e-03, 1.328e-03, -2.5982e-04, 1.6297e-05),
    13: (-2.2949, 1.7254e-02, -7.217e-03, 2.1782e-03, -3.1059e-04, 1.539e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10, 7: 12}  # number: front surface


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
