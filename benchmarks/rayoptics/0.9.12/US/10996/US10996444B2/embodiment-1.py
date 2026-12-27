"""US10996444B2/embodiment-1: miniature camera lens, 8 elements, 1.09 mm, f/2.16. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.09 / 2.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.005, 0.85, (1.589, 61.3)),  # 1
    (2.846, 1.87, None),
    (-46.127, 0.7, (1.544, 55.9)),
    (1.216, 1.167, None),
    (-4.523, 0.65, (1.544, 56)),  # 5
    (6.856, 0.05, None),
    (3.373, 1.118, (1.632, 23.6)),
    (-7.06, 0.05, None),
    (2.062, 0.794, (1.515, 60.6)),
    (-11.261, -0.041, None),  # 10
    (0.0, 0.18, None),  # 11: stop
    (3.718, 0.671, (1.639, 23.5)),
    (0.785, 0.01, (1.55, 43.9)),
    (0.693, 2.625, (1.534, 55.9)),
    (-3.098, 0.8, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.2, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.104, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (90.0, 8.748e-03, -3.8317e-03, 2.0968e-03, -5.5985e-04, 7.4883e-05, 0.0),
    4: (-0.28881, -4.2587e-02, -2.7218e-03, -2.7222e-02, 4.3407e-02, -2.9217e-02, -3.9686e-06),
    5: (0.90777, -1.807e-01, 3.8031e-02, 4.6708e-03, 2.6697e-03, 2.5448e-29, 0.0),
    6: (32.674, -1.6712e-01, 7.8629e-02, -2.0414e-02, 1.6913e-03, 2.8855e-29, 7.3501e-03),
    7: (5.2433, -2.6939e-02, -8.3418e-03, 3.0754e-03, -6.63e-03, 2.5127e-29, 0.0),
    8: (-90.0, 8.5932e-04, -3.4253e-03, 1.8548e-02, -1.6382e-02, 2.5127e-29, 0.0),
    9: (-0.56681, 9.9483e-03, -3.9098e-03, 3.9793e-02, 4.6365e-03, 2.5127e-29, -1.8984e-33),
    10: (90.0, -2.2384e-01, 3.4382e-01, -2.4682e-01, 1.4749e-01, 4.1565e-03, -1.8984e-33),
    12: (-90.0, -6.5434e-02, -1.3481e-01, 4.4396e-01, -5.0682e-01, 2.3668e-01, 0.0),
    13: (-0.53404, -2.9739e-01, 1.5612e-01, -9.1886e-02, 5.6614e-02, -6.3164e-02, -3.4799e-04),
    14: (-0.84822, -5.4899e-01, 9.4604e-01, -1.2498e+00, 1.0367e+00, -3.4067e-01, 0.0),
    15: (-12.527, -2.4036e-02, 6.53e-03, 2.7652e-03, -5.5232e-03, 2.2901e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 12, 8: 14}  # number: front surface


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
