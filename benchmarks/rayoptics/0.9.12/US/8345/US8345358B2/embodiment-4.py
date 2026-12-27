"""US8345358B2/embodiment-4: miniature camera lens, 5 elements, 5 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.94127, 0.5, (1.544, 55.9)),  # 1
    (1.3714, 2.976, None),
    (5.7307, 0.502, (1.544, 55.9)),
    (23.8095, 0.05, None),
    (0.0, 0.109, None),  # 5: stop
    (5.079, 2.073, (1.62, 60.3)),
    (-5.079, 0.55, None),
    (20.0, 0.6, (1.65, 21.4)),
    (3.1917, 0.347, None),
    (-38.4615, 0.583, (1.544, 55.9)),  # 10
    (-4.5299, 3.0, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 2.151, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-4.71822, 1.50564e-03, 1.46424e-04, -5.95934e-05, 3.02944e-06, 0.0, 0.0),
    2: (-1.55203, 2.65024e-02, 2.29291e-03, 1.35079e-04, 3.55351e-05, 0.0, 0.0),
    3: (-0.672801, -4.66217e-03, 2.53702e-03, -9.49677e-04, 1.66026e-04, 0.0, 0.0),
    4: (-85.0842, -8.89413e-03, 2.3235e-03, -8.85654e-04, 1.72681e-04, 0.0, 0.0),
    8: (-87.2604, -4.82135e-02, 6.84826e-03, -9.04923e-04, 8.56167e-05, 2.41286e-05, -4.28322e-06),
    9: (-10.3828, -1.89238e-02, 1.48434e-03, 7.48503e-04, -5.45223e-05, 0.0, 0.0),
    10: (1.0, -8.82586e-03, 4.69088e-03, 4.87148e-04, -1.35961e-04, 0.0, 0.0),
    11: (-18.8095, -1.94206e-02, 9.14502e-03, -3.55597e-04, -8.16617e-05, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
