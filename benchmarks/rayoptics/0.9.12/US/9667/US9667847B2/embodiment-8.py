"""US9667847B2/embodiment-8: miniature camera lens, 4 elements, 3.9 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.9 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.271, 0.963, (1.535, 55.7)),  # 1
    (-3.217, -0.058, None),
    (0.0, 0.108, None),  # 3: stop
    (-4.805, 0.575, (1.639, 23.5)),
    (2.373, 0.562, None),  # 5
    (-3.335, 0.45, (1.639, 23.5)),
    (-1.707, 0.144, None),
    (-1.531, 0.28, (1.544, 55.9)),
    (-24.253, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.443, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-3.6477, 2.1476e-01, -3.8252e-01, 1.1206e+00, -2.2628e+00, 2.2325e+00, -8.8159e-01),
    2: (8.9737, -1.4846e-01, 1.2366e+00, -4.6978e+00, 1.0277e+01, -1.1457e+01, 4.9083e+00),
    4: (18.741, -1.5241e-01, 2.395e+00, -1.218e+01, 3.6202e+01, -5.4468e+01, 3.2021e+01),
    5: (1.297, 1.6074e-01, -2.7328e-01, 6.2536e+00, -3.2013e+01, 8.5172e+01, -8.2056e+01),
    6: (1.0024, -2.1697e-01, -7.2383e-01, 1.7359e+00, -2.292e+00, -2.879e+00, 8.1971e+00),
    7: (-4.7011, 7.6612e-02, -1.4738e+00, 3.9842e+00, -6.0518e+00, 4.5244e+00, -1.0852e+00),
    8: (0.29984, 4.4889e-01, -2.0383e+00, 5.6654e+00, -8.5144e+00, 6.7475e+00, -2.1461e+00),
    9: (2.0539, -3.9183e-02, -3.6964e-01, 8.6227e-01, -1.0082e+00, 5.8735e-01, -1.3194e-01),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
out["bf"] = first_order(lens).bfl
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
