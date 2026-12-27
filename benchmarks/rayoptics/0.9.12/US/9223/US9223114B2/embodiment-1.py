"""US9223114B2/embodiment-1: miniature camera lens, 5 elements, 3.33 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.33 / 2.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.18, None),  # 1: stop
    (1.586, 0.405, (1.544, 55.9)),
    (2.275, 0.208, None),
    (4.022, 0.359, (1.544, 55.9)),
    (11.552, 0.05, None),  # 5
    (3.971, 0.344, (1.64, 23.3)),
    (4.103, 0.498, None),
    (-1.409, 0.64, (1.544, 55.9)),
    (-0.722, 0.03, None),
    (3.073, 0.586, (1.64, 23.3)),  # 10
    (0.915, 0.7, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.57, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.5588, 7.8195e-03, 7.4731e-01, -3.8195e+00, 8.8762e+00, -1.014e+01, 4.4155e+00, 0.0),
    3: (-0.62411, -8.5375e-02, 7.502e-02, -1.197e+00, 2.5136e+00, -3.0208e+00, 1.5649e+00, 0.0),
    4: (-53.221, 3.2756e-02, -4.0936e-01, 6.6153e-01, -2.5465e+00, 3.8917e+00, -1.6682e+00, 0.0),
    5: (-1.0, -3.5685e-01, -8.3747e-01, 5.8941e+00, -1.9467e+01, 3.5122e+01, -3.0856e+01, 1.0364e+01),
    6: (-16.869, -4.1969e-01, 2.5113e-01, -7.7146e-01, 2.0137e+00, -1.4137e+00, 5.749e-02, -5.1326e-02),
    7: (1.0373, -6.1095e-02, -1.2725e-01, 3.6719e-01, -4.9184e-01, 4.2197e-01, -2.1912e-01, 4.836e-02),
    8: (-1.3412, 7.5191e-03, -2.272e-01, 5.4957e-01, -4.3724e-01, 1.3973e-01, 2.0262e-02, -2.1087e-02),
    9: (-1.8997, 8.9705e-02, -4.3772e-01, 6.5161e-01, -5.8677e-01, 3.9083e-01, -1.5054e-01, 2.3028e-02),
    10: (0.51963, -9.8671e-02, 4.9581e-02, -2.0483e-02, 5.5017e-03, -9.0968e-04, 8.1938e-05, -3.1678e-06),
    11: (-7.11, -4.266e-02, 1.6306e-02, -4.1897e-03, 5.4025e-04, -1.0303e-05, -4.9109e-06, 3.7124e-07),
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
