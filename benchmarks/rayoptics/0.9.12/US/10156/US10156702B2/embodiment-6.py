"""US10156702B2/embodiment-6: miniature camera lens, 6 elements, 4.3 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.3 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.448, None),  # 1: stop
    (1.698, 0.579, (1.545, 56)),
    (8.153, 0.063, None),
    (4.832, 0.23, (1.65, 21.5)),
    (1.879, 0.2, None),  # 5
    (2.578, 0.53, (1.56, 40)),
    (6.51, 0.33, None),
    (4.763, 0.335, (1.56, 40)),
    (7.376, 0.378, None),
    (10.257, 0.343, (1.56, 40)),  # 10
    (3.498, 0.185, None),
    (1.886, 0.764, (1.544, 55.9)),
    (1.63, 0.35, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.495, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.66009, 1.8376e-02, 3.3538e-03, 8.3711e-03, -1.7284e-02, 1.2674e-02, -3.8155e-03, 0.0),
    3: (15.277, 3.2332e-02, 1.0295e-02, -1.2153e-01, 1.1886e-01, -3.8594e-02, 1.7767e-03, 0.0),
    4: (8.9083, -6.2924e-02, 1.405e-01, -3.2148e-01, 3.2587e-01, -1.4393e-01, 2.2452e-02, 0.0),
    5: (-2.4975, -6.983e-02, 2.1567e-01, -3.7359e-01, 4.1594e-01, -2.3224e-01, 5.3259e-02, 0.0),
    6: (3.1722, -7.6473e-02, 2.3615e-02, 8.2828e-02, -3.6595e-01, 5.1351e-01, -3.4086e-01, 8.5951e-02),
    7: (-65.432, -2.0458e-02, -6.362e-02, 1.987e-01, -3.9563e-01, 3.9856e-01, -2.1705e-01, 4.8257e-02),
    8: (-1.0, -3.3262e-02, -2.8576e-01, 6.5486e-01, -9.091e-01, 7.1394e-01, -3.0315e-01, 5.1318e-02),
    9: (-1.0, 5.9749e-03, -2.6125e-01, 3.7205e-01, -3.0781e-01, 1.3711e-01, -2.3525e-02, 0.0),
    10: (38.766, 9.1298e-02, -2.591e-01, 2.5964e-01, -2.1772e-01, 9.5361e-02, -1.7058e-02, 7.6466e-04),
    11: (-7.2388, -1.4222e-01, 2.0253e-01, -1.9798e-01, 1.0077e-01, -2.731e-02, 3.7975e-03, -2.1481e-04),
    12: (-7.0031, -3.132e-01, 1.9835e-01, -7.8952e-02, 2.2854e-02, -4.4473e-03, 4.9749e-04, -2.3684e-05),
    13: (-4.4173, -1.522e-01, 8.0635e-02, -3.3288e-02, 8.9571e-03, -1.4505e-03, 1.2531e-04, -4.3253e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
