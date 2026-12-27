"""US12287458B2/embodiment-7: camera lens, 5 elements, 19.79 mm, f/3.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 19.79 / 3.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.198, None),  # 1: stop
    (3.854, 1.299, (1.544, 56)),
    (17.012, 0.343, None),
    (9.099, 0.32, (1.679, 18.4)),
    (5.911, 2.872, None),  # 5
    (-42.967, 0.476, (1.66, 20.4)),
    (20.407, 2.862, None),
    (-74.271, 1.169, (1.66, 20.4)),
    (-8.526, 0.1, None),
    (-18.948, 0.3, (1.544, 56)),  # 10
    (9.118, 3.0, None),
    (0.0, 0.439, (1.517, 64.2)),
    (0.0, 3.22, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.040757, 4.8677e-04, -4.8678e-05, 2.6177e-05, -5.9482e-06, 6.3589e-07, -3.6204e-08, 8.4011e-10),
    3: (26.725, 9.8152e-04, -2.471e-05, -1.5036e-05, -1.6482e-06, 3.7802e-07, -2.0957e-08, -1.4511e-10),
    4: (4.4709, 1.1128e-04, 1.0725e-03, -9.5668e-05, 8.4339e-06, -5.9532e-07, 2.0732e-10, 1.2007e-09),
    5: (2.9659, -5.5476e-04, 1.3699e-03, -7.5971e-05, 1.7295e-05, -8.8552e-07, -1.2865e-07, 2.6699e-08),
    6: (49.597, -4.549e-04, 2.341e-03, -1.5082e-04, -1.7681e-05, 8.8346e-07, 3.5648e-07, -3.7871e-08),
    7: (21.31, 8.8582e-04, 2.5819e-03, -1.468e-04, -2.6758e-06, -2.6008e-07, 8.5237e-08, -1.8718e-08),
    8: (-4.8952, -6.1421e-03, 6.5682e-04, 6.8313e-06, 2.1139e-06, -6.7988e-07, 4.5586e-08, -1.027e-09),
    9: (-0.78738, -5.8596e-03, 6.6435e-04, -2.8926e-05, -5.335e-06, 1.7843e-06, -1.4491e-07, 3.6176e-09),
    10: (-90.0, -1.1546e-02, 1.3686e-03, -1.8633e-04, 1.0358e-05, 1.25e-06, -1.4841e-07, 4.0405e-09),
    11: (-37.123, -3.8762e-03, 3.3728e-05, 3.2134e-06, 1.4063e-06, -7.3063e-08, -1.4552e-09, 1.3455e-10),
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
