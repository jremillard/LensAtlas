"""US12710621B2/embodiment-6: wide-angle lens, 4 elements, 1.98 mm, f/2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 1.98 / 2.42

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.119, None),  # 1: stop
    (0.7578, 0.261, (1.534, 56)),
    (1.9534, 0.064, None),
    (0.0, 0.096, None),
    (-4.8127, 0.158, (1.669, 19.5)),  # 5
    (66.6667, 0.12, None),
    (-1.8695, 0.255, (1.551, 44.8)),
    (-0.8628, 0.242, None),
    (0.0, 0.552, None),
    (4.1105, 0.226, (1.534, 56)),  # 10
    (0.7691, 0.324, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (0.0297253, -3.1538583e-01, 1.49049146e+01, -2.76162238e+02, 2.87906423e+03, -1.64630783e+04, 4.40062417e+04, -1.10932794e+04, -1.29499699e+05, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-1.42256, -2.09245678e-01, 1.18037005e+01, -5.07090219e+02, 1.0892142e+04, -1.35958952e+05, 9.65130977e+05, -3.62218438e+06, 5.55323516e+06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (6.59943, -1.54925841e+00, 3.18951034e+01, -1.70421698e+03, 5.21599552e+04, -9.82057985e+05, 1.16424061e+07, -8.71651709e+07, 3.99195276e+08, -1.01874202e+09, 1.10686793e+09, 0.0, 0.0, 0.0),
    6: (-98.7323, -9.42501615e-01, 1.03485009e+00, 2.39209608e+02, -8.42043447e+03, 1.47001874e+05, -1.54645355e+06, 1.03911419e+07, -4.48959422e+07, 1.20624155e+08, -1.83014772e+08, 1.19417126e+08, 0.0, 0.0),
    7: (2.68778, -1.65053829e-03, -1.46556225e+01, 4.79969093e+02, -8.76174966e+03, 1.02205361e+05, -7.76664662e+05, 3.90054577e+06, -1.2852741e+07, 2.66900806e+07, -3.16104876e+07, 1.6234811e+07, 0.0, 0.0),
    8: (-0.881532, -2.03154597e-01, 3.15403904e+00, -6.85232676e+01, 1.23358023e+03, -1.40532489e+04, 1.07202812e+05, -5.56844927e+05, 2.00712874e+06, -5.04759272e+06, 8.70182629e+06, -9.78936853e+06, 6.45645498e+06, -1.88800853e+06),
    10: (-28.3382, -2.07940207e+00, 5.01539657e+00, -9.45149374e+00, 1.39307748e+01, -1.44297066e+01, 1.01699835e+01, -4.84001326e+00, 1.52753612e+00, -3.04116571e-01, 3.36893505e-02, -1.34580385e-03, -4.11161259e-05, 0.0),
    11: (-0.996074, -2.32113805e+00, 6.41767747e+00, -1.429329e+01, 2.3595572e+01, -2.85858718e+01, 2.54072552e+01, -1.65479403e+01, 7.85158033e+00, -2.67420237e+00, 6.34905974e-01, -9.94512703e-02, 9.20790366e-03, -3.80407998e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
