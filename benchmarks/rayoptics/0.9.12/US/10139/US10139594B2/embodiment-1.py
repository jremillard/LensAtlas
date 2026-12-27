"""US10139594B2/embodiment-1: camera lens, 4 elements, 11.55 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 11.55 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.299, None),  # 1: stop
    (4.607, 2.139, (1.545, 56)),
    (-6.264, 0.218, None),
    (-10.123, 2.59, (1.639, 23.5)),
    (9.659, 0.499, None),  # 5
    (10.346, 1.013, (1.639, 23.3)),
    (32.494, 0.527, None),
    (-1.866, 0.43, (1.544, 55.9)),
    (-2.918, 0.771, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 3.242, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.28922, -4.7858e-03, 6.2797e-04, -1.8834e-03, 1.2877e-03, -4.9953e-04, 9.6468e-05, -7.2123e-06),
    3: (3.7255, -2.7359e-03, -1.6123e-03, 1.1079e-03, -2.814e-04, 4.0205e-05, -2.6956e-06, 0.0),
    4: (15.031, 7.0808e-03, -9.6466e-04, 1.1546e-03, -1.5895e-04, -2.8192e-06, 1.3662e-06, 0.0),
    5: (-65.107, -3.1548e-03, 1.1715e-03, 6.3816e-04, -1.0513e-04, 9.3966e-06, 0.0, 0.0),
    6: (-90.0, -4.1911e-02, 3.1214e-03, -4.8993e-03, 2.6066e-03, -7.5813e-04, 9.9395e-05, 0.0),
    7: (87.701, -4.8599e-02, 1.8951e-02, -6.0491e-03, 1.1626e-03, -1.1122e-04, 1.5963e-06, 0.0),
    8: (-0.27975, 7.5987e-04, 6.2405e-02, -3.2223e-02, 8.6768e-03, -1.1925e-03, 6.0621e-05, 4.0831e-07),
    9: (0.051928, 1.071e-02, 3.3931e-02, -2.0084e-02, 6.1153e-03, -1.1107e-03, 1.1212e-04, -4.7566e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
