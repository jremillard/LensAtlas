"""US8520320B1/embodiment-6: miniature camera lens, 6 elements, 5.15 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.15 / 3.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.8303, 1.185, (1.544, 55.9)),  # 1
    (43.4783, 0.1, None),
    (1.45546, 0.31, (1.607, 26.6)),
    (0.89787, 0.546, None),
    (0.0, 0.03, None),  # 5: stop
    (3.3814, 1.029, (1.544, 55.9)),
    (-2.00201, 0.394, None),
    (4.172, 0.357, (1.634, 23.8)),
    (2.53916, 0.303, None),
    (-83.3333, 0.568, (1.544, 55.9)),  # 10
    (18.8679, 0.582, None),
    (-1.7247, 0.801, (1.53, 55.8)),
    (-3.9494, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.21, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-2.04718, -2.17012e-02, -4.41988e-03, -2.38211e-05, 3.06559e-04, -2.15113e-05, -2.1043e-06, 0.0),
    2: (-50.0, -4.45617e-02, 7.89316e-03, -5.23895e-04, 9.02895e-06, 0.0, 0.0, 0.0),
    3: (-0.1817, -7.98794e-02, -5.574e-03, 9.20063e-03, -4.49552e-03, 0.0, 0.0, 0.0),
    4: (-0.0862386, -1.45956e-01, -5.57595e-02, -1.12545e-02, -1.66448e-02, 0.0, 0.0, 0.0),
    6: (5.14144, -3.56516e-02, -6.1344e-02, 1.58454e-01, -2.74934e-01, 1.69417e-01, 0.0, 0.0),
    7: (-0.0517013, -1.475e-01, 7.26353e-02, -5.95215e-02, 1.35776e-02, 0.0, 0.0, 0.0),
    8: (3.0022, -2.8734e-01, 5.04236e-02, -6.1423e-02, 8.55692e-02, -7.14523e-02, 2.58273e-02, 0.0),
    9: (0.440286, -1.71335e-01, 1.63639e-02, 3.56915e-02, -3.14071e-02, 1.41808e-02, -2.42668e-03, 0.0),
    10: (50.0, -3.35086e-02, -1.38308e-02, 6.5459e-03, 2.48983e-03, 9.85721e-04, -1.0295e-03, 1.55565e-04),
    11: (-50.0, -2.63165e-02, -1.84343e-02, 7.61041e-03, -1.01003e-03, 0.0, 0.0, 0.0),
    12: (-0.388369, 9.24109e-02, -2.14115e-02, 4.6412e-03, -2.00729e-04, -2.26665e-05, 0.0, 0.0),
    13: (-9.48854, -1.17215e-01, 2.18395e-02, 2.89703e-03, -1.95947e-03, 3.95522e-04, -2.78993e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
