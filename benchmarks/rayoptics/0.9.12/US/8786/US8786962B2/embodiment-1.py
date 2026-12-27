"""US8786962B2/embodiment-1: miniature camera lens, 5 elements, 4.12 mm, f/2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.12 / 2.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.236, None),  # 1: stop
    (1.49021, 0.532, (1.544, 55.9)),
    (11.3311, 0.161, None),
    (5.0283, 0.24, (1.64, 23.3)),
    (1.91706, 0.278, None),  # 5
    (10.6265, 0.302, (1.544, 55.9)),
    (-5.5876, 0.433, None),
    (-0.88828, 0.31, (1.64, 23.3)),
    (-1.09992, 0.174, None),
    (2.13692, 0.834, (1.544, 55.9)),  # 10
    (1.77066, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.627, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.0882368, -9.49026e-05, 1.47005e-02, -9.90199e-02, 1.88222e-01, -1.76773e-01, 1.58427e-02, 0.0),
    3: (14.3813, -8.94813e-02, 1.11182e-01, -1.27401e-01, -7.96151e-03, 4.63379e-03, -9.53415e-03, 0.0),
    4: (-30.8812, -2.38188e-01, 4.7023e-01, -4.86212e-01, 1.84972e-01, -6.53358e-03, 1.59569e-02, 0.0),
    5: (-9.11873, -8.76965e-02, 3.63516e-01, -3.50489e-01, 1.83133e-01, -3.03684e-03, -1.27106e-02, 0.0),
    6: (6.23829, -7.28141e-02, -1.17823e-01, 2.32438e-01, -1.37703e-02, -2.76493e-01, 3.4561e-01, -1.5563e-01),
    7: (-100.0, -1.16227e-02, -1.21691e-01, 1.74021e-01, -3.38359e-02, 6.44453e-04, -1.21573e-04, 0.0),
    8: (-3.12516, 1.33181e-01, -4.13386e-01, 4.56595e-01, -1.52967e-01, 1.04527e-02, -8.71682e-03, 1.12974e-03),
    9: (-0.603526, 1.78308e-01, -1.29284e-01, 4.24394e-02, 6.03634e-02, -7.83357e-03, -2.04666e-02, 5.30103e-03),
    10: (-15.4678, -1.62775e-01, 5.33275e-02, -1.1899e-02, 1.61749e-03, 5.32732e-04, -1.68601e-04, 3.27417e-06),
    11: (-9.23752, -8.60366e-02, 2.65098e-02, -8.12e-03, 1.56011e-03, -1.76634e-04, 7.60865e-06, 0.0),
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
