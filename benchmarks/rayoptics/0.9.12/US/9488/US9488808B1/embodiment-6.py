"""US9488808B1/embodiment-6: miniature camera lens, 6 elements, 6.64 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.64 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.565, None),  # 1: stop
    (1.645, 0.959, (1.544, 55.9)),
    (-16.378, 0.05, None),
    (-327.261, 0.312, (1.64, 23.3)),
    (3.367, 0.342, None),  # 5
    (-20.548, 0.688, (1.64, 23.3)),
    (-11.786, 0.192, None),
    (-4.629, 0.369, (1.535, 55.7)),
    (18.302, 0.305, None),
    (14.846, 0.889, (1.583, 30.2)),  # 10
    (11.74, 0.905, None),
    (-5.89, 0.655, (1.535, 55.7)),
    (-9.012, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.343, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-6.0856, 1.6354e-01, -9.5112e-02, 6.481e-02, -2.6287e-02, 5.4449e-03, -2.1812e-04, 0.0),
    3: (-63.201, -1.0258e-01, 3.537e-01, -5.1555e-01, 3.9813e-01, -1.5873e-01, 2.5505e-02, 0.0),
    4: (90.0, -1.5336e-01, 5.3225e-01, -7.5979e-01, 6.1084e-01, -2.6359e-01, 4.5761e-02, 0.0),
    5: (8.3036, -1.282e-01, 3.4697e-01, -3.6554e-01, 2.3945e-01, 9.9876e-02, -1.3693e-01, 0.0),
    6: (-0.35874, -1.3432e-01, 1.9922e-01, -2.5834e-02, 2.0638e-02, 2.2134e-03, -2.0233e-02, 0.0),
    7: (72.581, -2.1663e-01, 3.3638e-01, -1.4447e-01, -6.8415e-02, 2.328e-01, -1.3067e-01, 0.0),
    8: (16.923, -2.904e-01, 5.901e-01, -6.0034e-01, 3.0872e-01, 5.3265e-02, -7.3259e-02, 0.0),
    9: (90.0, -2.1927e-01, 4.0595e-01, -5.4914e-01, 4.0317e-01, -1.523e-01, 2.5999e-02, 0.0),
    10: (90.0, -2.1458e-01, 1.3552e-01, -1.0528e-01, 2.9096e-02, -8.9e-04, 4.6334e-04, 0.0),
    11: (-1.5797, -1.0822e-01, 7.3259e-02, -5.5572e-02, 3.4915e-02, -1.4939e-02, 3.5209e-03, -3.6027e-04),
    12: (3.8645, -1.1101e-01, 1.0273e-01, -6.0834e-02, 1.9007e-02, -3.0031e-03, 1.8567e-04, -3.1018e-06),
    13: (-21.027, -1.2081e-01, 8.8386e-02, -4.0606e-02, 9.7617e-03, -1.1948e-03, 4.9003e-05, 2.9172e-06),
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
