"""US8804252B2/embodiment-1: miniature camera lens, 4 elements, 1.21 mm, f/1.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.21 / 1.62

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.075, None),  # 1: stop
    (0.86991, 0.34, (1.544, 55.9)),
    (-1.1839, 0.03, None),
    (-100.0, 0.2, (1.64, 23.3)),
    (0.98489, 0.106, None),  # 5
    (-0.76239, 0.3, (1.544, 55.9)),
    (-0.45954, 0.03, None),
    (0.87238, 0.25, (1.544, 55.9)),
    (0.56901, 0.2, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.16, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.82114, 6.74537e-01, 3.6581e-01, 1.56708e+00, 1.96552e+01, 0.0, 0.0, 0.0),
    3: (-55.9563, 9.81525e-01, -5.73615e+00, -4.02782e+01, 4.58717e+02, 0.0, 0.0, 0.0),
    4: (1.0, 2.71228e+00, -5.17046e+01, 2.41815e+02, -9.08459e+02, 3.59382e+03, 0.0, 0.0),
    5: (3.34902, -1.15328e+00, -1.8534e+01, -8.88664e+01, 1.00746e+03, -1.68617e+03, 0.0, 0.0),
    6: (-8.29483, 1.28317e+00, -2.69364e+00, 7.47724e+01, -6.28048e+02, 3.13139e+03, 6.39396e+02, -2.72698e+04),
    7: (-4.65407, -2.59145e+00, 2.52062e+01, -4.33401e+01, 2.27496e+02, 1.86913e+03, -4.70831e+03, -2.80831e+04),
    8: (-3.33136, -3.01225e+00, 1.25806e+01, -3.21488e+01, 2.19236e+02, -1.95122e+03, 8.78897e+03, -1.5114e+04),
    9: (-4.42126, -3.6938e+00, 1.70322e+01, -5.64936e+01, 6.13411e+01, 2.10344e+02, -6.53078e+02, 3.61874e+02),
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
