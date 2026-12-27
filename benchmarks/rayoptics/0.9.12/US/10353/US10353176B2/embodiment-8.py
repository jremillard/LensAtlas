"""US10353176B2/embodiment-8: wide-angle lens, 6 elements, 2.03 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.03 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.065, None),  # 1: stop
    (-5.935, 0.349, (1.544, 55.9)),
    (-6.049, 0.054, None),
    (3.815, 0.28, (1.544, 55.9)),
    (-2.033, -0.12, None),  # 5
    (0.0, 0.15, None),
    (11.684, 0.21, (1.66, 20.4)),
    (3.452, 0.239, None),
    (-1.912, 0.835, (1.544, 55.9)),
    (-0.703, 0.03, None),  # 10
    (-15.804, 0.3, (1.66, 20.4)),
    (3.272, 0.03, None),
    (0.787, 0.32, (1.544, 55.9)),
    (0.525, 0.5, None),
    (0.0, 0.11, (1.517, 64.2)),  # 15
    (0.0, 0.399, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.8147e-01, -5.9666e-01, 2.9147e+00, -9.5408e+00, 0.0, 0.0, 0.0),
    3: (-14.67, -1.1302e+00, -5.9362e-01, 6.5746e+00, -1.2908e+01, 0.0, 0.0, 0.0),
    4: (-33.73, -6.9593e-01, -1.3599e+00, -2.5688e-01, 2.0539e+01, -5.3538e+01, 0.0, 0.0),
    5: (-8.3084, 3.4498e-01, -5.4598e+00, 2.0249e+01, -3.8241e+01, 2.5537e+01, 0.0, 0.0),
    7: (-86.338, -1.7166e-01, -3.2609e+00, 1.6997e+01, -4.0117e+01, 4.4005e+01, -1.739e+01, 0.0),
    8: (-17.03, -3.4921e-01, 1.7689e-01, 8.7606e-01, -2.6779e+00, 3.0703e+00, -1.6719e+00, 3.651e-01),
    9: (-13.125, -2.4362e-01, 4.1783e-01, -4.3965e-02, -3.9533e-01, 3.6842e-01, -1.3124e-01, 0.0),
    10: (-2.0568, -1.2983e-01, -8.2622e-02, 4.632e-01, -8.7985e-01, 8.1057e-01, -3.28e-01, 4.7227e-02),
    11: (-1.0, 1.6556e-01, -4.8674e-02, -2.462e-01, 3.0172e-01, -1.6409e-01, 4.2353e-02, -4.1203e-03),
    12: (-29.894, 2.6357e-01, -3.6537e-01, 2.402e-01, -9.7678e-02, 2.3993e-02, -3.1709e-03, 1.6907e-04),
    13: (-3.0326, -1.5685e-01, 2.6482e-02, -3.2741e-02, 2.8337e-02, -9.2099e-03, 1.3186e-03, -7.0755e-05),
    14: (-2.83, -1.5825e-01, 7.2407e-02, -3.3717e-02, 1.1658e-02, -2.4976e-03, 2.8502e-04, -1.2938e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
