"""US11016270B2/embodiment-1: miniature camera lens, 7 elements, 3.65 mm, f/1.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.65 / 1.72

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.592, 0.435, (1.544, 55.9)),  # 1
    (4.683, 0.025, None),
    (0.0, 0.154, None),  # 3: stop
    (-100.0, 0.394, (1.544, 55.9)),
    (-3.226, -0.087, None),  # 5
    (0.0, 0.117, None),
    (3.671, 0.26, (1.669, 19.5)),
    (1.972, 0.2, None),
    (12.015, 0.464, (1.559, 40.4)),
    (3.575, 0.039, None),  # 10
    (1.612, 0.314, (1.544, 55.9)),
    (3.292, 0.237, None),
    (-5.952, 0.718, (1.544, 55.9)),
    (-1.338, 0.232, None),
    (3.268, 0.606, (1.552, 48.7)),  # 15
    (1.011, 0.729, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.338, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.5612, -1.5267e-02, -1.0171e-02, 2.2218e-03, -4.9514e-03, 3.7466e-04, 0.0, 0.0),
    2: (-4.2691, -8.128e-02, -2.2735e-02, 2.3903e-02, -5.6423e-03, 0.0, 0.0, 0.0),
    4: (-57.652, -1.1459e-01, -5.0953e-02, 1.0536e-01, -4.9688e-02, 0.0, 0.0, 0.0),
    5: (-13.736, -8.9258e-02, -3.3267e-02, 9.9676e-02, -8.5379e-02, 2.0567e-02, 0.0, 0.0),
    7: (-9.9806, -7.2675e-02, 1.9437e-03, -4.8092e-03, -2.0352e-02, 1.0281e-02, 0.0, 0.0),
    8: (-3.4302, -8.0787e-02, 7.2308e-02, -9.2245e-02, 6.1689e-02, -2.4347e-02, 3.8443e-03, 0.0),
    9: (-58.541, -1.5617e-02, 3.2038e-02, -5.5434e-02, 5.63e-02, -4.2644e-02, 1.5577e-02, -1.8371e-03),
    10: (-99.0, -1.4892e-01, 1.5635e-01, -1.9499e-01, 1.45e-01, -6.5679e-02, 1.6444e-02, -1.5262e-03),
    11: (-15.181, 7.299e-03, -1.2363e-01, 9.2262e-02, -5.6804e-02, 2.7037e-02, -6.1148e-03, 4.2039e-04),
    12: (-5.8951, 2.5451e-03, -7.9294e-02, 1.3329e-02, 2.6043e-02, -2.3777e-02, 9.1987e-03, -1.2984e-03),
    13: (-10.605, -3.9627e-03, 2.6162e-02, -9.4728e-02, 9.0552e-02, -3.8569e-02, 8.3086e-03, -7.8834e-04),
    14: (-1.6452, -4.8194e-02, 1.2872e-01, -1.7482e-01, 1.19e-01, -3.7445e-02, 5.1264e-03, -2.1843e-04),
    15: (-99.0, -1.5044e-01, 5.6982e-02, -2.9305e-02, 1.6393e-02, -6.8266e-03, 1.4869e-03, -1.202e-04),
    16: (-5.083, -7.5354e-02, 3.0352e-02, -8.9325e-03, 1.6857e-03, -1.9927e-04, 1.3117e-05, -3.6193e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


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
