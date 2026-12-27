"""US9874725B2/embodiment-2: miniature camera lens, 7 elements, 5.989 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.989 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (64.91028933, 0.913, (1.661, 20.4)),  # 1
    (14.4826153, 1.595, None),
    (0.0, -0.342, None),  # 3: stop
    (10.93820877, 1.044, (1.565, 58)),
    (-14.4494082, 0.233, None),  # 5
    (5.059972876, 0.309, (1.661, 20.4)),
    (4.866862233, 0.697, None),
    (-8.477556859, 1.217, (1.565, 58)),
    (-4.307936397, 0.05, None),
    (7.260784728, 1.146, (1.565, 58)),  # 10
    (8.630842295, 0.88, None),
    (9.388679986, 0.737, (1.565, 58)),
    (-7.892702912, 1.338, None),
    (-3.56254802, 0.881, (1.65, 21.4)),
    (48.18184552, 0.05, None),  # 15
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (49.99995, 7.360305e-03, -2.957335e-04, 1.101595e-05, -4.4194e-07),
    2: (27.9227, 1.26425e-02, -2.365793e-04, 4.15008e-05, 1.075296e-06),
    4: (5.760561, 3.922884e-03, -2.120236e-04, -7.05206e-06, -1.240003e-06),
    5: (-49.99997, -3.19294e-03, 1.342868e-04, -4.088117e-05, -3.31994e-07),
    6: (2.068416, -1.662625e-02, 5.650779e-05, -2.577087e-04, 1.805632e-05),
    7: (-3.949502, -8.767811e-03, -1.092252e-04, -1.621837e-04, 1.898995e-05),
    8: (-19.06515, -3.386506e-03, 5.513072e-05, -6.157912e-05, 7.020584e-06),
    9: (-2.272195, -2.447066e-03, -6.78111e-04, 6.837325e-05, -2.253792e-06),
    10: (-13.92674, 3.588656e-04, -6.574513e-05, 9.885915e-07, -1.48362e-08),
    11: (-49.9982, -2.690186e-03, -1.237698e-04, -7.856537e-06, 7.398782e-07),
    12: (-46.69414, -1.958473e-03, -2.683946e-04, -1.179751e-05, -1.297506e-06),
    13: (-2.244437, -5.264652e-04, -1.071231e-05, -8.167301e-06, -5.707084e-07),
    14: (-0.5972517, -3.086291e-03, 1.547117e-04, -4.852919e-06, -2.937905e-07),
    15: (-50.0, -1.252305e-03, 2.024692e-06, 6.431002e-07, -6.545012e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
