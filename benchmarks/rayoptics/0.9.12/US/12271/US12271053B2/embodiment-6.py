"""US12271053B2/embodiment-6: miniature camera lens, 4 elements, 4.46 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.46 / 1.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.8605, 0.67, (1.553, 37.4)),  # 1
    (3.0999, 1.271, None),
    (3.4266, 1.437, (1.634, 20.4)),
    (-11.2065, 0.046, None),
    (0.0, 0.85, None),  # 5: stop
    (-4.0061, 1.968, (1.641, 19.5)),
    (-1.776, 0.06, None),
    (2.9071, 0.637, (1.656, 18.4)),
    (1.4876, 1.0, None),
    (0.0, 0.7, (1.508, 64.2)),  # 10
    (0.0, 2.078, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (53.6132, 5.8324003e-03, -4.79327741e-04, -1.39029317e-05, 5.77677176e-06, -7.7345609e-07, 0.0, 0.0),
    2: (1.05607, 1.04926591e-02, -1.17675202e-03, 2.1739732e-03, -1.18636774e-03, 3.60777631e-04, -4.08161888e-05, 0.0),
    3: (0.241408, -1.47086307e-04, 6.02074738e-04, 1.93423681e-04, -1.17576558e-04, 5.16964788e-05, -7.99483506e-06, 0.0),
    4: (-22.4555, -6.47836951e-03, 2.87793186e-04, -4.76984897e-04, 4.55754608e-04, -1.6382029e-04, 2.04565955e-05, 0.0),
    6: (-1.0503, -1.33178208e-02, -9.06275389e-03, 8.19287709e-03, -8.36384902e-03, 4.59032387e-03, -1.3696685e-03, 1.61075183e-04),
    7: (-4.59648, -3.12549389e-02, 7.16172098e-03, -2.41573072e-03, 5.73397548e-04, -8.70843899e-05, 6.24838e-06, -5.9882865e-08),
    8: (-10.1364, 1.08784158e-02, -3.89743938e-03, -9.00799811e-06, 2.12311178e-04, -5.50349562e-05, 5.31770621e-06, -1.50514209e-07),
    9: (-4.87032, 7.70761554e-03, -3.72253437e-04, -1.59527993e-03, 7.34796695e-04, -1.63339998e-04, 1.84240884e-05, -8.30137788e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
