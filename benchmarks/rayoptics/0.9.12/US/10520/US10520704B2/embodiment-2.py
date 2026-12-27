"""US10520704B2/embodiment-2: miniature camera lens, 7 elements, 6.06 mm, f/1.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 6.06 / 1.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.0, 1.89, (1.545, 56)),  # 1
    (2.524, 2.448, None),
    (-2.55, 1.0, (1.639, 23.5)),
    (-3.85, 0.1, None),
    (8.0, 1.173, (1.544, 55.9)),  # 5
    (-11.204, 0.48, None),
    (0.0, 2.185, None),  # 7: stop
    (10.536, 2.594, (1.534, 55.9)),
    (-7.419, 0.1, None),
    (18.249, 3.232, (1.534, 55.9)),  # 10
    (-2.967, 0.018, (1.485, 53.2)),
    (-3.816, 1.68, (1.639, 23.5)),
    (17.689, 2.0, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 1.102, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.1914, -1.8404e-03, -4.0436e-05, 8.8293e-06, -1.1203e-07),
    2: (-0.25242, -7.4277e-03, -5.5985e-04, 8.6644e-06, -4.2075e-06),
    3: (-3.4607, -5.8362e-03, -1.3002e-04, -4.7227e-05, 7.2041e-06),
    4: (-2.9513, 3.3273e-03, -7.032e-04, 9.5944e-05, -4.0895e-06),
    5: (3.745, -7.1915e-03, 9.111e-04, -6.8354e-05, 3.8246e-06),
    6: (-6.6418, -5.3363e-03, 7.405e-04, -6.7683e-05, 5.3963e-06),
    8: (3.3933, 1.0074e-03, -2.4153e-05, 4.7769e-06, -1.3618e-07),
    9: (-8.8169, -3.0414e-03, 2.857e-04, -1.2008e-06, -2.0303e-07),
    10: (-0.43642, -2.4479e-03, 1.3761e-05, 2.0379e-05, -1.2289e-06),
    11: (-5.646, -6.3455e-03, -9.2205e-04, 2.2483e-04, -1.2449e-05),
    12: (-0.98795, -3.6278e-03, 1.5999e-04, 9.3591e-07, 1.1068e-07),
    13: (-99.0, -7.1933e-04, 1.4126e-04, -9.0504e-06, 9.2691e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 7: 12}  # number: front surface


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
