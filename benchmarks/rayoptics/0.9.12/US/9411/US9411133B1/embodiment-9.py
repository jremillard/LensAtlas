"""US9411133B1/embodiment-9: miniature camera lens, 5 elements, 4.6 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.6 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.36, None),  # 1: stop
    (1.494, 0.646, (1.544, 55.9)),
    (82.713, 0.055, None),
    (2.938, 0.288, (1.639, 23.5)),
    (1.359, 0.882, None),  # 5
    (100.0, 0.307, (1.544, 55.9)),
    (-5.016, 0.17, None),
    (-1.114, 0.3, (1.639, 23.5)),
    (-1.262, 0.288, None),
    (1.963, 0.49, (1.544, 55.9)),  # 10
    (1.388, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.548, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.093626, 7.8555e-04, 2.0832e-02, -3.4772e-02, -2.6585e-02, 8.471e-02, -5.134e-02, 0.0),
    3: (20.0, -8.3642e-02, 1.3573e-01, -8.6292e-02, -1.9624e-02, 4.1441e-02, -2.0803e-02, 0.0),
    4: (-21.714, -1.1013e-01, 1.3978e-01, 2.5141e-02, -1.602e-01, 1.0144e-01, -1.1777e-02, 0.0),
    5: (-3.6218, 2.8869e-02, 6.4898e-02, 1.4436e-01, -2.2024e-01, 1.1647e-01, 3.5447e-02, 0.0),
    6: (1.0, -8.1038e-02, -7.984e-02, -2.3333e-01, 6.9395e-01, -8.7228e-01, 5.0337e-01, -1.1288e-01),
    7: (10.098, 3.6441e-02, -1.1569e-01, 4.6691e-02, -1.6742e-02, 1.2441e-03, 2.4424e-03, 0.0),
    8: (-7.3671, -2.3904e-01, 7.7734e-01, -1.2095e+00, 1.1413e+00, -6.1794e-01, 1.7823e-01, -2.1565e-02),
    9: (-0.7233, 4.4522e-02, 2.196e-01, -3.4449e-01, 2.8848e-01, -1.1085e-01, 1.6437e-02, -3.8674e-04),
    10: (-21.12, -1.7965e-01, 1.0024e-01, -5.473e-02, 2.663e-02, -7.3097e-03, 9.7659e-04, -4.9765e-05),
    11: (-8.2277, -1.307e-01, 6.6308e-02, -3.1237e-02, 1.0794e-02, -2.4103e-03, 3.0722e-04, -1.607e-05),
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
