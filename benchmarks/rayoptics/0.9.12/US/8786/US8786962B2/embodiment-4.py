"""US8786962B2/embodiment-4: miniature camera lens, 5 elements, 3.55 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.55 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.092, None),  # 1: stop
    (1.94797, 0.45, (1.544, 55.9)),
    (-31.25, 0.181, None),
    (8.9533, 0.24, (1.65, 21.4)),
    (2.52476, 0.128, None),  # 5
    (8.4034, 0.366, (1.544, 55.9)),
    (-3.2038, 0.408, None),
    (-0.78757, 0.28, (1.64, 23.3)),
    (-0.99416, 0.17, None),
    (2.0186, 1.034, (1.544, 55.9)),  # 10
    (1.46629, 0.6, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.537, -3.89411e-02, 1.56745e-02, -2.58259e-01, 2.1963e-01, -1.68723e-01, 1.00132e-02, 0.0),
    3: (-90.0, -1.7262e-01, 6.26265e-02, -1.68041e-01, 6.09314e-02, 2.17502e-02, -1.34458e-02, 0.0),
    4: (20.0, -3.11479e-01, 4.58229e-01, -4.2185e-01, 1.96084e-01, 5.00937e-04, 1.12362e-02, 0.0),
    5: (-28.7528, -1.6578e-01, 2.41629e-01, -2.32866e-01, 8.31474e-02, -1.07609e-02, -4.24614e-03, 0.0),
    6: (-90.0, -1.47101e-01, -7.83866e-02, 2.30262e-01, 2.8571e-02, -2.77643e-01, 3.42937e-01, -1.60393e-01),
    7: (-16.4913, -3.65469e-02, -1.20018e-01, 1.18188e-01, 3.93477e-02, -3.36696e-02, 9.78754e-04, 0.0),
    8: (-2.8254, 1.03572e-01, -4.25124e-01, 4.54637e-01, -1.7121e-01, -3.00278e-02, -1.02499e-02, 3.47989e-03),
    9: (-0.686047, 1.95177e-01, -1.20829e-01, 4.30592e-02, 5.73241e-02, -1.70984e-02, -1.85179e-02, 1.20208e-02),
    10: (-20.6212, -1.46016e-01, 4.54654e-02, -1.56447e-02, 2.74964e-03, 8.66152e-04, -5.56226e-05, -5.24432e-05),
    11: (-8.00311, -5.82103e-02, 1.93389e-02, -6.54035e-03, 1.34373e-03, -1.53336e-04, 7.16877e-06, 0.0),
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
