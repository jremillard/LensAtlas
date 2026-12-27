"""US10156702B2/embodiment-5: miniature camera lens, 6 elements, 4.35 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.35 / 1.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.469, None),  # 1: stop
    (1.773, 0.556, (1.544, 55.9)),
    (4.633, 0.098, None),
    (3.988, 0.23, (1.66, 20.4)),
    (2.097, 0.197, None),  # 5
    (2.461, 0.508, (1.544, 55.9)),
    (7.555, 0.459, None),
    (3.892, 0.32, (1.639, 23.5)),
    (4.246, 0.411, None),
    (3.52, 0.341, (1.544, 55.9)),  # 10
    (3.011, 0.328, None),
    (2.401, 0.578, (1.535, 55.8)),
    (1.508, 0.35, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.405, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.74518, 1.6659e-02, -8.2422e-04, 8.8885e-03, -1.7872e-02, 1.1945e-02, -3.1187e-03, 0.0),
    3: (-15.604, 2.533e-02, 2.5218e-02, -1.2955e-01, 1.1294e-01, -2.9185e-02, -8.7342e-04, 0.0),
    4: (-2.0537, -6.871e-02, 1.344e-01, -3.1061e-01, 3.2897e-01, -1.4994e-01, 2.4304e-02, 0.0),
    5: (-2.9128, -7.8633e-02, 1.8599e-01, -3.6763e-01, 4.2667e-01, -2.383e-01, 5.0437e-02, 0.0),
    6: (2.9262, -8.22e-02, 6.0945e-02, -1.1277e-01, 9.4077e-02, -6.5922e-02, 3.4548e-02, -1.229e-02),
    7: (-90.0, -2.3456e-02, -8.33e-03, 3.8825e-02, -1.1427e-01, 1.2182e-01, -6.7011e-02, 1.4262e-02),
    8: (8.5109, -1.3583e-01, 5.3202e-02, -1.713e-01, 2.7968e-01, -3.1242e-01, 1.8162e-01, -4.5853e-02),
    9: (-6.8732, -9.5672e-02, 1.6116e-02, -1.12e-02, 1.4659e-03, -4.4049e-04, 7.2481e-04, 0.0),
    10: (-74.631, 7.1806e-02, -1.3535e-01, 5.1718e-02, -7.527e-03, -1.4458e-02, 8.8845e-03, -1.3463e-03),
    11: (-86.416, 3.1736e-02, -1.4245e-02, -2.8399e-02, 1.9879e-02, -5.3774e-03, 6.9493e-04, -3.6413e-05),
    12: (-34.648, -2.2385e-01, 1.1422e-01, -3.1437e-02, 5.8384e-03, -7.5702e-04, 6.178e-05, -2.3303e-06),
    13: (-8.5448, -1.1918e-01, 5.8791e-02, -2.4374e-02, 6.4571e-03, -1.0085e-03, 8.5238e-05, -2.9981e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
