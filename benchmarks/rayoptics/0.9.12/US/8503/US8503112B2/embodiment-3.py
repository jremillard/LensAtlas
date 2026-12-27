"""US8503112B2/embodiment-3: miniature camera lens, 4 elements, 4.79 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.79 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.9466, 0.78, (1.53, 55.8)),  # 1
    (-31.25, 0.05, None),
    (0.0, 0.821, None),  # 3: stop
    (12.5, 0.393, (1.65, 21.4)),
    (3.7512, 0.17, None),  # 5
    (-23.7921, 2.198, (1.544, 55.9)),
    (-1.31988, 0.095, None),
    (3.0628, 0.743, (1.544, 55.9)),
    (1.03026, 1.2, None),
    (0.0, 0.7, (1.517, 64.2)),  # 10
    (0.0, 0.461, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.19727, -7.33388e-03, -1.07196e-03, -3.00491e-03, 1.17702e-03, -5.4389e-04, 0.0, 0.0),
    2: (-1.0, -1.56104e-02, -8.19252e-03, 2.59569e-03, -2.04136e-03, 3.6676e-04, 0.0, 0.0),
    4: (-1.0, -1.11832e-01, 4.26939e-02, -3.86726e-02, 1.52964e-02, -3.48922e-03, 0.0, 0.0),
    5: (-3.97482, -6.31839e-02, 1.3928e-02, -4.11234e-03, 3.21658e-04, 4.62439e-06, 0.0, 0.0),
    6: (83.0, 3.8178e-02, -4.42618e-02, 3.23748e-02, -1.50341e-02, 4.23539e-03, -6.45928e-04, 4.10478e-05),
    7: (-3.11828, -3.20284e-02, 1.6235e-03, 1.83835e-04, -7.00756e-05, 1.7321e-05, 5.54363e-07, 0.0),
    8: (-14.6842, -3.06491e-02, -1.60063e-03, 6.45929e-04, 1.41811e-05, -1.36466e-05, 1.99732e-07, -3.14882e-07),
    9: (-3.77578, -2.68326e-02, 2.25418e-03, 1.44495e-04, -9.20982e-05, 1.31228e-05, -9.86069e-07, 3.18006e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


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
