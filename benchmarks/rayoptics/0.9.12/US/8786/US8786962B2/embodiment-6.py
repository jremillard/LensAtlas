"""US8786962B2/embodiment-6: miniature camera lens, 5 elements, 3.85 mm, f/2.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.85 / 2.72

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.155, None),  # 1: stop
    (1.53691, 0.602, (1.544, 55.9)),
    (12.0124, 0.098, None),
    (-4.849, 0.24, (1.65, 21.4)),
    (-93.4579, 0.258, None),  # 5
    (8.0942, 0.283, (1.544, 55.9)),
    (-5.7561, 0.433, None),
    (-0.84009, 0.28, (1.64, 23.3)),
    (-1.03817, 0.187, None),
    (2.77117, 1.011, (1.544, 55.9)),  # 10
    (1.60962, 0.6, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.441, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.192293, -6.35001e-03, 2.18335e-02, -1.22634e-01, 1.96544e-01, -1.68771e-01, 5.32871e-03, 0.0),
    3: (20.0, -1.47648e-01, 2.61083e-02, -5.77285e-02, 7.63358e-02, 4.02608e-02, -8.43956e-03, 0.0),
    4: (-73.4947, -2.70171e-01, 3.9135e-01, -3.14101e-01, 2.30682e-01, -1.28767e-03, -6.15793e-02, 0.0),
    5: (20.0, -1.66946e-01, 3.37259e-01, -2.33866e-01, 1.67676e-02, -1.74359e-03, 4.72999e-03, 0.0),
    6: (-41.9497, -1.85e-01, -1.294e-01, 1.88037e-01, 4.52168e-03, -2.28478e-01, 3.05477e-01, -1.549e-01),
    7: (10.5642, -6.20851e-02, -1.61939e-01, 1.2191e-01, 8.61444e-02, -2.08141e-02, -5.4484e-03, 0.0),
    8: (-2.50052, 1.03726e-01, -4.1904e-01, 4.53469e-01, -1.71137e-01, -2.17403e-02, 6.84839e-04, -3.3503e-03),
    9: (-0.670785, 1.9708e-01, -1.24276e-01, 4.41607e-02, 5.56099e-02, -2.47016e-02, -2.72078e-02, 1.58864e-02),
    10: (-35.3868, -1.46016e-01, 4.54654e-02, -1.56447e-02, 2.74964e-03, 8.66152e-04, -5.56226e-05, -5.24432e-05),
    11: (-9.21211, -5.82103e-02, 1.93389e-02, -6.54035e-03, 1.34373e-03, -1.53336e-04, 7.16877e-06, 0.0),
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
