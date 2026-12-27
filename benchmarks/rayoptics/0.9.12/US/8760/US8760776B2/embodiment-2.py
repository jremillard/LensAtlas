"""US8760776B2/embodiment-2: miniature camera lens, 4 elements, 1.83 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.83 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.085, None),  # 1: stop
    (0.7376, 0.339, (1.544, 55.9)),
    (3.4548, 0.108, None),
    (-40.0, 0.2, (1.634, 23.8)),
    (2.1315, 0.152, None),  # 5
    (-1.96365, 0.382, (1.544, 55.9)),
    (-0.38061, 0.045, None),
    (-89.285714, 0.2, (1.544, 55.9)),
    (0.442332, 0.3, None),
    (0.0, 0.2, (1.516, 64.1)),  # 10
    (0.0, 0.309, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.421401, 1.40093e-01, -1.69183e+00, 1.63735e+01, -8.41605e+01, 0.0, 0.0, 0.0),
    3: (-72.0801, -7.28454e-01, -4.37255e+00, -2.27535e-01, -1.31259e+01, 0.0, 0.0, 0.0),
    4: (1.0, -1.95851e+00, -3.25869e+00, -1.95248e+01, 2.7833e+02, -5.42223e+02, 0.0, 0.0),
    5: (15.6204, -7.43681e-01, -2.53624e+00, 1.20808e+01, 0.0, 0.0, 0.0, 0.0),
    6: (14.7558, 7.59983e-01, 6.15507e-01, 2.8405e+01, -3.71676e+02, 1.7639e+03, -3.85025e+03, 2.82114e+03),
    7: (-4.03453, -5.98845e-01, 2.91641e+00, 1.39758e+01, -4.9536e+01, -2.37767e+01, 2.00428e+02, -1.73128e+02),
    8: (1.0, -7.45617e-01, 2.44634e+00, -4.27448e+00, 6.21852e+00, -7.00715e+00, 4.72589e+00, -1.3508e+00),
    9: (-7.99008, -1.02207e+00, 2.87904e+00, -6.60847e+00, 1.01685e+01, -9.97783e+00, 5.65782e+00, -1.37835e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
