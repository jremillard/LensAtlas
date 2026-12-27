"""US10670833B2/embodiment-6: wide-angle lens, 6 elements, 2.75 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.75 / 1.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.194, 3.192, (1.729, 54.7)),  # 1
    (2.961, 2.473, None),
    (-94.426, 4.444, (1.834, 37.3)),
    (-5.638, 0.409, None),
    (0.0, 0.472, None),  # 5: stop
    (8.676, 0.55, (1.66, 20.4)),
    (4.771, 0.321, None),
    (-28.996, 1.068, (1.511, 56.8)),
    (17.139, 0.371, None),
    (2.281, 2.432, (1.544, 56)),  # 10
    (-2.049, 0.336, None),
    (-1.046, 0.748, (1.66, 20.4)),
    (-1.927, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 2.214, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (-53.578, -2.7514e-02, -1.1174e-03, -5.368e-05, -1.7901e-04, 0.0, 0.0, 0.0),
    7: (0.87986, -3.5651e-02, 4.3575e-03, -3.1586e-03, 1.2947e-03, -2.3496e-04, 1.5078e-05, 0.0),
    8: (-55.653, 5.191e-03, -6.2241e-04, -1.3556e-03, 8.5966e-04, -1.6585e-04, 1.0814e-05, 0.0),
    9: (24.716, -9.2004e-02, 3.8694e-02, -1.4055e-02, 3.3069e-03, -4.2181e-04, 2.2388e-05, 0.0),
    10: (-7.2996, -8.4347e-03, -3.1726e-04, 2.6315e-04, -1.1955e-04, 2.3468e-05, -1.9297e-06, 0.0),
    11: (-0.68914, 6.369e-02, -2.5674e-02, 7.408e-03, -1.5267e-03, 2.081e-04, -1.6326e-05, 5.7048e-07),
    12: (-2.402, 4.2054e-02, -2.5213e-02, 8.5131e-03, -1.8585e-03, 2.3941e-04, -1.5736e-05, 4.079e-07),
    13: (-2.4975, 4.9912e-02, -1.8346e-02, 4.667e-03, -8.0105e-04, 8.3983e-05, -4.6978e-06, 1.0698e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
