"""US8576498B2/table-16: miniature camera lens, 5 elements, 3.26 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.26 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.722397, 0.475, (1.53, 55.8)),  # 1
    (-17.564458, 0.179, None),
    (0.0, -0.025, None),  # 3: stop
    (2.039145, 0.35, (1.634, 23.8)),
    (1.361101, 0.248, None),  # 5
    (9.118799, 0.664, (1.535, 56.3)),
    (-1.270115, 0.459, None),
    (-0.841349, 0.595, (1.607, 26.6)),
    (-1.791941, 0.07, None),
    (1.409477, 0.884, (1.535, 56.3)),  # 10
    (1.312832, 0.405, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.375, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (3.02221, 4.25961e-02, 2.03079e-02, 1.95642e-02, -2.17286e-02, 2.36549e-02, 0.0, 0.0),
    2: (-20.0, 9.38867e-02, 8.41057e-02, -1.77362e-01, 2.89712e-01, -1.39804e-01, 0.0, 0.0),
    4: (1.81589, -1.81055e-01, 1.03442e-01, -5.01006e-01, 1.29555e+00, -2.12119e+00, 0.0, 0.0),
    5: (-1.27614, -2.06402e-01, 1.84377e-01, -3.88595e-01, 6.12348e-01, -5.12463e-01, 0.0, 0.0),
    6: (20.0, -7.5719e-02, -1.2091e-01, 3.23539e-01, -8.06574e-01, 5.46858e-01, 0.0, 0.0),
    7: (-3.94719, -1.84232e-01, -1.24669e-01, 1.65269e-01, -3.70162e-02, -1.64329e-01, 0.0, 0.0),
    8: (-5.00628, -1.21106e-01, 9.7762e-03, 1.06136e-01, -3.17441e-02, -3.05174e-02, -3.08256e-03, 0.0),
    9: (-3.39387, -1.75358e-04, -3.78529e-02, 7.96447e-02, -4.12473e-02, 1.30703e-02, -2.406e-03, 0.0),
    10: (-9.28897, -1.54067e-01, 1.44772e-02, 2.23371e-02, -1.56705e-02, 1.09028e-03, 2.4255e-03, -5.78299e-04),
    11: (-5.66396, -7.13963e-02, 2.19512e-02, -5.12878e-03, 1.92539e-04, 5.05435e-05, 2.59295e-06, -1.48388e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
