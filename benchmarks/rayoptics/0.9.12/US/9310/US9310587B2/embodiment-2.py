"""US9310587B2/embodiment-2: miniature camera lens, 5 elements, 3.17 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.17 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-11.152, 0.374, (1.57, 55.9)),  # 1
    (-2.407, -0.02, None),
    (0.0, 0.05, None),  # 3: stop
    (1.588, 0.251, (1.65, 21.4)),
    (1.203, 0.264, None),  # 5
    (8.734, 1.243, (1.544, 55.9)),
    (-1.911, 0.37, None),
    (-0.518, 0.27, (1.65, 21.4)),
    (-0.844, 0.05, None),
    (1.173, 0.92, (1.544, 55.9)),  # 10
    (1.787, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.63, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 5.5311e-02, -7.454e-03, -3.2582e-01, 9.9213e-01, -1.4063e+00, 9.7107e-01, -2.6508e-01),
    2: (-21.77, 1.0533e-02, -4.3353e-02, -4.5053e-03, 2.4934e-01, -6.9089e-01, 7.5454e-01, -3.0124e-01),
    4: (-15.639, 2.3955e-01, -8.1719e-01, 1.8677e+00, -3.4158e+00, 4.0669e+00, -2.7851e+00, 7.967e-01),
    5: (-7.1229, 9.5589e-03, -6.4081e-02, -9.758e-03, -1.4231e-01, 3.6037e-01, -3.787e-01, 1.5184e-01),
    6: (3.9595, -2.4772e-02, 1.2946e-01, -5.2592e-01, 1.1391e+00, -1.4176e+00, 9.0502e-01, -2.218e-01),
    7: (-9.4389, -1.8824e-01, 1.8978e-01, -3.0844e-01, 3.1379e-01, -1.0391e-01, -3.8973e-02, 2.2802e-02),
    8: (-2.5583, 6.3544e-02, -6.1368e-01, 1.2527e+00, -1.2296e+00, 7.5358e-01, -2.9637e-01, 5.4328e-02),
    9: (-3.2378, 2.4227e-03, -2.1169e-01, 3.5317e-01, -2.0685e-01, 5.715e-02, -9.1907e-03, 1.0902e-03),
    10: (-6.8842, -6.6756e-02, 2.4473e-02, -3.8449e-02, 3.3292e-02, -1.5487e-02, 3.7564e-03, -3.8796e-04),
    11: (-6.3531, 4.9858e-03, -3.2875e-02, 1.7641e-02, -5.2888e-03, 9.1334e-04, -8.61e-05, 3.3468e-06),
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
