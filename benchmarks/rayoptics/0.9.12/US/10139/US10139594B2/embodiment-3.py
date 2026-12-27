"""US10139594B2/embodiment-3: camera lens, 4 elements, 11.43 mm, f/3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 11.43 / 3.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.346, None),  # 1: stop
    (4.167, 2.0, (1.545, 56)),
    (-9.655, 0.074, None),
    (-12.241, 2.5, (1.639, 23.5)),
    (16.719, 1.438, None),  # 5
    (15.978, 1.132, (1.639, 23.5)),
    (15.143, 0.201, None),
    (-2.507, 0.438, (1.544, 55.9)),
    (-3.817, 1.5, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 2.051, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.050562, -3.9118e-03, 7.9392e-04, -1.8563e-03, 1.2773e-03, -5.042e-04, 1.0066e-04, -8.0525e-06),
    3: (0.45312, 1.2709e-03, -3.1221e-03, 4.6942e-04, -2.0595e-04, 7.6956e-05, -8.9898e-06, 0.0),
    4: (-4.8023, 7.9279e-03, -2.0429e-03, 4.0149e-04, -2.2402e-04, 9.382e-05, -1.1378e-05, 0.0),
    5: (-49.483, 2.9258e-03, 8.7172e-04, 2.9654e-06, -8.3816e-05, 2.6653e-05, 0.0, 0.0),
    6: (34.267, -4.1184e-02, -9.8692e-04, -4.3264e-03, 2.7767e-03, -8.0304e-04, 9.9759e-05, 0.0),
    7: (-39.937, -5.3526e-02, 1.8193e-02, -6.1437e-03, 1.1931e-03, -1.043e-04, 3.3327e-06, 0.0),
    8: (-0.56607, 3.217e-02, 4.5673e-02, -3.2558e-02, 1.0819e-02, -2.0364e-03, 2.0844e-04, -8.955e-06),
    9: (-0.66774, 4.3171e-02, 2.1565e-02, -1.7575e-02, 5.5776e-03, -9.7258e-04, 8.9675e-05, -3.3269e-06),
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
