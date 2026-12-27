"""US8705182B1/embodiment-7: miniature camera lens, 5 elements, 3.66 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.66 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.16, None),  # 1: stop
    (1.343, 0.351, (1.514, 56.8)),
    (4.382, 0.095, None),
    (62.994, 0.23, (1.634, 23.8)),
    (9.389, 0.421, None),  # 5
    (63.793, 0.265, (1.634, 23.8)),
    (6.131, 0.233, None),
    (-7.657, 0.788, (1.544, 55.9)),
    (-1.202, 0.804, None),
    (-2.094, 0.25, (1.514, 56.8)),  # 10
    (2.789, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.274, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.4146, 1.3792e-01, -3.7792e-02, 2.5388e-01, -8.1904e-01, 1.2744e+00, -9.3645e-01),
    3: (-45.318, -6.8726e-02, 1.1917e-02, -1.3162e-01, 3.7295e-01, 5.3106e-02, -7.9435e-01),
    4: (100.0, -1.7332e-01, 1.9642e-01, 5.2482e-01, -1.5201e+00, 2.2152e+00, -1.4979e+00),
    5: (-27.973, -6.09e-02, 3.0959e-01, 6.18e-02, 1.399e-01, -5.4178e-01, 4.3818e-01),
    6: (100.0, -3.0336e-01, 1.1491e-01, -1.1063e-01, 4.1011e-01, -2.5858e-01, 0.0),
    7: (-100.0, -1.5856e-01, 3.5488e-02, -1.4851e-02, 8.9575e-02, -4.145e-02, 0.0),
    8: (30.721, 2.8055e-02, 5.5687e-02, -1.363e-01, 1.368e-01, -6.2747e-02, 1.1303e-02),
    9: (-3.9034, -1.336e-01, 1.424e-01, -8.6591e-02, 3.2595e-02, -5.9036e-03, 2.207e-04),
    10: (-6.9643, -3.4344e-02, -3.6362e-02, 2.3116e-02, -7.2444e-03, 1.0792e-03, -2.3849e-05),
    11: (-1.3588, -9.0541e-02, 2.5912e-02, -6.924e-03, 1.2763e-03, -1.469e-04, 7.7306e-06),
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
