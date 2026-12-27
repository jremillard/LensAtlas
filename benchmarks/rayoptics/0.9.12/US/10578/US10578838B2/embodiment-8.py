"""US10578838B2/embodiment-8: miniature camera lens, 5 elements, 5.16 mm, f/2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.16 / 2.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.414, None),  # 1: stop
    (1.391, 0.575, (1.545, 56.1)),
    (6.814, 0.176, None),
    (-8.767, 0.23, (1.669, 19.5)),
    (5.752, 0.223, None),  # 5
    (0.0, 0.215, None),
    (9.736, 0.368, (1.669, 19.5)),
    (-41.003, 0.607, None),
    (-4.354, 0.3, (1.584, 28.2)),
    (-3.637, 1.101, None),  # 10
    (-2.304, 0.32, (1.534, 55.9)),
    (-209.432, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.362, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.69418, -1.845e-02, -3.7976e-02, 2.5565e-02, -2.3207e-02, 0.0, 0.0, 0.0),
    3: (2.5285, -6.8816e-03, 1.7672e-02, 7.1381e-02, -2.4794e-02, 2.1316e-02, 0.0, 0.0),
    4: (88.514, 4.2646e-02, 1.2185e-01, -2.2423e-02, 5.8855e-03, -4.865e-02, 0.0, 0.0),
    5: (-4.5209, 6.9756e-02, 1.3342e-01, 7.5233e-02, -1.1025e-01, 0.0, 0.0, 0.0),
    7: (-98.99, -1.0462e-01, -1.0122e-02, 1.4065e-01, -2.2459e-01, 2.7797e-01, -1.2314e-01, 0.0),
    8: (-99.0, -1.1273e-01, -1.0312e-01, 2.6466e-01, -3.5409e-01, 2.8123e-01, -7.8984e-02, 0.0),
    9: (0.0, 1.0339e-02, -6.1192e-02, -1.8102e-01, 1.4457e-01, -1.5503e-02, -4.4445e-03, 0.0),
    10: (-17.008, 4.7152e-02, 2.709e-02, -2.3195e-01, 2.4296e-01, -1.1323e-01, 2.6129e-02, -2.4592e-03),
    11: (-1.7188, 4.819e-02, -3.7334e-03, -1.3098e-02, 5.8509e-03, -1.0176e-03, 7.8986e-05, -2.1936e-06),
    12: (0.16216, -8.1263e-03, 3.8102e-03, -5.3817e-03, 1.8099e-03, -3.1476e-04, 2.9492e-05, -1.1209e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
