"""US9091801B2/embodiment-1: miniature camera lens, 5 elements, 3.82 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.82 / 2.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.857, 0.528, (1.544, 55.9)),
    (-9.706, 0.06, None),
    (-2.539, 0.399, (1.583, 30.2)),
    (-2.253, 0.1, None),  # 5
    (3.166, 0.265, (1.65, 21.4)),
    (1.67, 0.518, None),
    (8.634, 0.567, (1.53, 55.8)),
    (6.045, 0.304, None),
    (2.25, 0.846, (1.535, 55.7)),  # 10
    (1.655, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.206, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.0246, -1.9827e-02, 1.4052e-03, -3.4011e-01, 4.488e-01, -3.3542e-01, -7.8802e-02),
    3: (-1.0, -3.4712e-01, 1.3032e-01, 1.0407e+00, -2.6311e+00, 1.8683e+00, -2.067e-01),
    4: (6.5958, -9.3802e-02, 5.384e-01, 2.3407e-01, -1.6947e+00, 1.3857e+00, 0.0),
    5: (-6.5807, 2.1652e-01, -6.9872e-03, -3.7677e-01, 1.9671e-01, -4.2291e-02, 0.0),
    6: (-1.0, 3.3947e-02, -6.7734e-02, -2.6786e-01, 4.0194e-01, -2.5386e-01, 0.0),
    7: (-6.3823, 1.3713e-02, 5.6619e-02, -1.1087e-01, -1.4047e-02, 1.5838e-01, -8.2604e-02),
    8: (-1.0, -2.1767e-02, 2.5524e-02, -7.399e-02, 6.5783e-02, -3.6985e-02, 8.8002e-03),
    9: (-10.0, -1.4164e-01, 1.1626e-01, -5.1717e-02, 9.258e-03, 6.1947e-04, -3.3838e-04),
    10: (-0.58973, -2.6532e-01, 4.5104e-02, 1.4261e-02, -4.0166e-03, -1.2517e-04, 5.7627e-05),
    11: (-0.80076, -1.7669e-01, 5.7785e-02, -1.7371e-02, 3.4365e-03, -3.9952e-04, 2.0098e-05),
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
