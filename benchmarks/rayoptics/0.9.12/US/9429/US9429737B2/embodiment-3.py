"""US9429737B2/embodiment-3: miniature camera lens, 6 elements, 3.55 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.55 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.574, 0.346, (1.535, 56.3)),  # 1
    (2.806, 0.092, None),
    (0.0, -0.025, None),  # 3: stop
    (1.524, 0.385, (1.535, 56.3)),
    (3.157, 0.175, None),  # 5
    (-47.338, 0.401, (1.535, 56.3)),
    (-2.701, 0.203, None),
    (-0.995, 0.384, (1.65, 21.4)),
    (-2.084, 0.05, None),
    (1.675, 0.271, (1.544, 55.9)),  # 10
    (3.917, 0.539, None),
    (2.072, 0.759, (1.544, 55.9)),
    (1.419, 0.492, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.431, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (4.0516, -4.578e-02, 6.2555e-02, -1.1436e-01, 8.4659e-02, -4.4091e-02, 0.0, 0.0),
    2: (-20.0, -2.7783e-01, 8.2816e-01, -1.4711e+00, 1.3255e+00, -5.0718e-01, 0.0, 0.0),
    4: (-6.9413, -2.55e-01, 6.0931e-01, -1.435e+00, 1.3215e+00, -6.0009e-01, 0.0, 0.0),
    5: (-2.4089, -2.3385e-01, -1.9765e-01, -2.797e-02, -2.0127e-01, 5.0831e-02, 4.4139e-01, 0.0),
    6: (3.0, -1.9707e-01, -1.4305e-01, -2.6778e-01, 5.3741e-03, -2.2991e-02, 5.4529e-01, 0.0),
    7: (1.6846, -1.9899e-01, -7.1543e-02, 8.0587e-02, 1.121e-01, -2.618e-01, 1.6534e-01, 0.0),
    8: (-2.2294, -2.5792e-01, 9.9928e-02, 5.476e-01, -6.7341e-01, 4.6885e-01, -1.6181e-01, 0.0),
    9: (2.1292, -2.0725e-01, 3.0706e-01, -2.1587e-02, -9.5863e-02, 1.1108e-01, -2.4769e-02, 0.0),
    10: (-7.8245, 7.8826e-02, -1.9025e-01, 9.2275e-02, -3.0406e-02, -9.285e-04, 2.3757e-03, 0.0),
    11: (3.0, 1.7557e-01, -3.8131e-01, 3.0878e-01, -1.7157e-01, 6.0698e-02, -1.1501e-02, 8.6055e-04),
    12: (-9.1879, -1.9002e-01, 3.5324e-02, 1.8523e-02, -1.0336e-02, 2.2036e-03, -2.3069e-04, 9.7129e-06),
    13: (-3.3478, -1.8222e-01, 9.7623e-02, -4.2574e-02, 1.2934e-02, -2.4524e-03, 2.5592e-04, -1.1161e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
