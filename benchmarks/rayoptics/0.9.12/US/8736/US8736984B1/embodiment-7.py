"""US8736984B1/embodiment-7: miniature camera lens, 5 elements, 2.51 mm, f/2.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.51 / 2.78

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.014, None),  # 1: stop
    (1.265, 0.399, (1.535, 55.7)),
    (45.77, 0.165, None),
    (4.263, 0.24, (1.64, 23.3)),
    (1.91, 0.163, None),  # 5
    (-3.485, 0.391, (1.544, 55.9)),
    (-0.632, 0.03, None),
    (-0.727, 0.555, (1.64, 23.3)),
    (-1.064, 0.03, None),
    (1.0, 0.3, (1.535, 55.7)),  # 10
    (0.496, 0.5, None),
    (0.0, 0.145, (1.517, 64.2)),
    (0.0, 0.385, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.53819, -2.9203e-02, -8.1592e-02, -1.2772e+00, 2.2724e+00, -7.8122e+00, -8.4562e-01, 0.0),
    3: (50.0, -3.9458e-01, -5.19e-01, -8.3925e-01, 4.3663e-01, -5.2613e+00, 9.7616e+00, 0.0),
    4: (47.203, -7.8582e-01, -1.2756e+00, 5.8884e-01, 2.5308e+00, -2.7473e+01, 4.6743e+01, 0.0),
    5: (-1.5981, -4.2997e-01, -9.4795e-01, 2.2248e-01, 8.8241e+00, -3.3066e+01, 3.9771e+01, 0.0),
    6: (17.067, -3.5726e-01, -9.9407e-01, 4.9002e+00, -4.0353e+00, -9.92e+00, 4.6887e+01, -4.4431e+01),
    7: (-2.8111, -5.379e-02, -7.1375e-01, 3.2573e+00, -5.6468e+00, 4.0775e+00, 4.5775e+00, 0.0),
    8: (-4.4204, 5.8416e-01, -1.0928e+00, 4.3839e+00, -1.8037e+01, 3.7029e+01, -3.9769e+01, 1.7195e+01),
    9: (-9.3323, -1.9105e-01, 1.7481e+00, -5.2461e+00, 8.9466e+00, -8.2422e+00, 3.7621e+00, -6.6463e-01),
    10: (-1.5003, -1.6163e+00, 3.8352e+00, -7.8788e+00, 1.0994e+01, -8.9358e+00, 3.6567e+00, -6.9162e-01),
    11: (-3.6872, -6.7761e-01, 1.2656e+00, -1.9819e+00, 2.0684e+00, -1.3291e+00, 4.7313e-01, -7.1223e-02),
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
