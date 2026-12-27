"""US9829679B2/embodiment-3: miniature camera lens, 6 elements, 5.903 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.903 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (8.488624861, 1.3, (1.544, 55.96)),
    (-6.852713513, 0.0, None),
    (0.0, 0.206, None),
    (7.325343525, 0.3, (1.642, 22.46)),  # 5
    (3.285499885, 0.473, None),
    (7.220255188, 1.162, (1.544, 55.96)),
    (305.205, 0.453, None),
    (-3.005750366, 1.131, (1.544, 55.96)),
    (-4.361067535, 0.025, None),  # 10
    (6.348885088, 0.68, (1.584, 29.88)),
    (-2.977022761, 0.209, None),
    (11.74164183, 1.117, (1.642, 22.46)),
    (1.923425401, 0.772, None),
    (0.0, 0.2, (1.517, 64.13)),  # 15
    (0.0, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (19.88964, -1.389285e-03, -1.019225e-02, 1.057971e-02, -7.502058e-03, 2.823289e-03, -5.453225e-04, 3.757486e-05),
    3: (-5.691422, -1.076361e-02, 3.766392e-03, -4.305212e-03, 1.381834e-03, -2.477427e-04, 2.644413e-05, -2.306551e-06),
    5: (8.409697, -6.201521e-02, 2.912899e-02, -1.922216e-02, 8.10536e-03, -2.489938e-03, 4.574517e-04, -3.626002e-05),
    6: (0.5393334, -7.171917e-02, 2.614006e-02, -1.141198e-02, 2.974907e-03, -5.17762e-04, 6.040088e-05, -3.423159e-06),
    7: (-16.27552, -1.444273e-02, 2.699065e-04, -7.441999e-04, 9.385217e-05, 3.883673e-05, -7.373304e-06, 3.414247e-07),
    8: (-0.0001802908, 6.956247e-03, -1.917305e-02, 9.958992e-03, -2.967654e-03, 4.720149e-04, -3.707166e-05, 1.149031e-06),
    9: (-0.1077835, 4.85258e-02, -5.060293e-02, 2.733693e-02, -7.519023e-03, 1.112085e-03, -8.355826e-05, 2.505886e-06),
    10: (-24.71856, -1.596116e-01, 7.782915e-02, -2.54886e-02, 5.789929e-03, -8.216869e-04, 6.389045e-05, -2.050156e-06),
    11: (2.53365, -1.208191e-01, 6.107873e-02, -1.945542e-02, 3.845662e-03, -4.643019e-04, 3.093989e-05, -8.597551e-07),
    12: (-0.1070255, 8.661858e-02, -3.676763e-02, 9.084662e-03, -1.364045e-03, 1.273213e-04, -7.007254e-06, 1.865574e-07),
    13: (-89.9808, 4.31325e-02, -2.521738e-02, 6.059937e-03, -8.348822e-04, 6.755965e-05, -2.994242e-06, 5.649823e-08),
    14: (-3.332659, -1.375647e-02, 1.05645e-03, 1.020157e-06, -8.490673e-06, 7.302147e-07, -2.630087e-08, 3.5826e-10),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
