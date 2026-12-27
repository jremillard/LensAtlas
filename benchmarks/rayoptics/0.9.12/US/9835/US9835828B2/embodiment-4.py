"""US9835828B2/embodiment-4: miniature camera lens, 5 elements, 2.67 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.67 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (95.20661, 7.779928, (1.7725, 49.62)),  # 1
    (7.42868, 15.33653, None),
    (0.0, -0.15309, None),  # 3: stop
    (5.36805, 1.129431, (1.607, 26.6)),
    (2.7974, 0.124765, None),  # 5
    (3.43634, 1.804387, (1.565, 58)),
    (-7.28982, 1.206457, None),
    (3.65813, 1.737963, (1.565, 58)),
    (-6.80087, 0.312396, None),
    (-5.89778, 0.613885, (1.65, 21.4)),  # 10
    (4.2614, 0.7, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 1.250999, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.698409, -1.03074e-02, -1.02374e-03, 4.42233e-05, -1.93844e-05, 7.43486e-07, -5.21505e-12),
    5: (-2.996609, -7.24491e-03, -2.96856e-04, 8.08904e-05, -2.87226e-06, -1.23955e-07, 1.64886e-08),
    6: (-3.954761, -4.31867e-03, 1.78538e-04, 9.38088e-06, -1.34457e-06, 9.08612e-09, 2.77623e-09),
    7: (0.183807, -1.39486e-02, 1.57033e-03, -1.68263e-04, 6.73538e-06, 2.92408e-07, -4.12652e-08),
    8: (-5.185619, -1.81404e-03, 3.00621e-04, 5.42816e-05, -9.48829e-06, 2.67535e-07, 7.22659e-09),
    9: (-22.79217, -3.00968e-03, 1.62684e-03, -2.39275e-04, -6.59457e-05, 1.30969e-05, -5.48989e-07),
    10: (-11.05268, 2.06877e-03, -8.95221e-04, -4.09098e-04, 4.0737e-05, -2.46793e-06, 5.79423e-07),
    11: (0.760819, 2.37006e-03, -2.4248e-03, 2.56997e-05, 8.02185e-06, 6.02923e-06, -1.11235e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
