"""US9880373B2/embodiment-4: miniature camera lens, 5 elements, 6.31 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.31 / 2.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.5, None),  # 1: stop
    (1.457, 0.764, (1.544, 56)),
    (12.08, 0.323, None),
    (-5.548, 0.342, (1.66, 20.4)),
    (-19.196, 0.181, None),  # 5
    (-5.796, 0.32, (1.66, 20.4)),
    (160.862, 1.42, None),
    (-3.796, 0.33, (1.544, 56)),
    (7.266, 0.273, None),
    (13.503, 0.817, (1.66, 20.4)),  # 10
    (-34.443, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.317, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.3082, 5.1169e-02, 2.3679e-02, -3.3515e-02, 3.8104e-02, -1.6171e-02, 0.0, 0.0),
    3: (-41.469, 4.5971e-02, -5.9938e-02, 5.6887e-02, -5.8829e-02, 2.2436e-02, 0.0, 0.0),
    4: (-89.388, 5.8127e-02, -2.2682e-01, 3.6281e-01, -4.9663e-01, 4.5413e-01, -1.7317e-01, 0.0),
    5: (-89.916, 1.2807e-01, -5.0291e-01, 5.2973e-01, -3.5753e-01, 2.0641e-01, -9.6e-02, 0.0),
    6: (-88.473, 8.5893e-02, -3.8081e-01, 1.2617e-01, 4.3029e-01, -8.3436e-01, 3.7764e-01, 0.0),
    7: (-1.0, 1.7623e-01, -4.9364e-02, -7.8056e-02, 2.7341e-01, -2.5243e-01, 6.8824e-02, 0.0),
    8: (-24.268, -1.9803e-02, -2.87e-02, 2.5751e-02, -8.3224e-03, 1.4313e-03, -1.3235e-04, 5.1319e-06),
    9: (-89.11, 5.8357e-02, -7.335e-02, 3.7245e-02, -1.1808e-02, 2.2929e-03, -2.4566e-04, 1.086e-05),
    10: (-1.0, -3.2357e-02, 3.5309e-02, -2.7997e-02, 8.9661e-03, -1.4005e-03, 1.0984e-04, -3.6485e-06),
    11: (-87.813, -6.9236e-02, 4.0441e-02, -1.8995e-02, 4.5302e-03, -6.2819e-04, 5.5255e-05, -2.3065e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
