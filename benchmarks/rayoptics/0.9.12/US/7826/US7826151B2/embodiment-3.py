"""US7826151B2/embodiment-3: miniature camera lens, 5 elements, 3.82 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.82 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.038, None),  # 1: stop
    (1.97505, 0.619, (1.544, 55.9)),
    (-6.5009, 0.208, None),
    (-6.5734, 0.457, (1.632, 23.4)),
    (5.7286, 0.726, None),  # 5
    (-2.46821, 0.442, (1.544, 55.9)),
    (-1.45351, 0.07, None),
    (1.92135, 0.5, (1.544, 55.9)),
    (1.86875, 0.2, None),
    (7.0366, 0.446, (1.53, 55.8)),  # 10
    (1.79673, 0.5, None),
    (0.0, 0.55, (1.517, 64.2)),
    (0.0, 0.14, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.0905029, -6.23356e-03, -1.00111e-02, -4.91068e-02, 1.22597e-02, 0.0),
    3: (-1.0, -2.22204e-02, -1.36874e-01, 8.59699e-02, -3.83427e-02, 0.0),
    4: (14.083, -3.25962e-02, -2.5382e-01, 2.90832e-01, -8.90063e-02, 0.0),
    5: (-16.7187, 3.06667e-02, -2.31584e-01, 2.69048e-01, -1.41802e-01, 3.13361e-02),
    6: (-4.11064, 3.00032e-01, -2.30071e-01, 8.86575e-02, -1.33785e-02, -7.34373e-03),
    7: (-0.866158, 1.96052e-01, 1.40082e-02, -3.62703e-02, 8.22598e-03, 0.0),
    8: (-4.88703, -1.32396e-01, 3.1897e-02, -5.81289e-03, -5.35146e-04, 0.0),
    9: (-4.37347, -8.86036e-02, 2.78597e-02, -1.12211e-02, 2.05881e-03, -1.874e-04),
    10: (-20.0, -1.27544e-02, 9.139e-04, 3.42219e-04, 9.50879e-05, -1.87141e-05),
    11: (-8.89658, -4.40696e-02, 5.60032e-03, 5.9004e-04, -1.14925e-04, 0.0),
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
