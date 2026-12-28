"""US8339718B1/embodiment-5: miniature camera lens, 5 elements, 4.15 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.15 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.108, None),  # 1: stop
    (1.93862, 0.688, (1.544, 55.9)),
    (-7.1712, 0.114, None),
    (-4.3144, 0.286, (1.64, 23.3)),
    (-19.5695, 0.594, None),  # 5
    (-3.3322, 0.309, (1.64, 23.3)),
    (-17.301, 0.203, None),
    (5.2283, 1.033, (1.544, 55.9)),
    (-1.0181, 0.275, None),
    (-0.93094, 0.345, (1.544, 55.9)),  # 10
    (7.7966, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.331, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.25062, 5.17002e-03, -3.0545e-02, 2.86215e-02, -4.14979e-02, -3.36566e-02, 5.15176e-03, 0.0),
    3: (-1.0, -8.15068e-02, 4.25363e-02, -1.73139e-01, 3.98324e-03, 1.18791e-01, -5.35846e-02, 0.0),
    4: (3.0, -5.09176e-02, 9.90341e-02, -3.01628e-01, 2.01033e-01, -1.07113e-01, 8.38942e-02, 0.0),
    5: (3.0, -3.14626e-02, 2.17779e-02, -1.01686e-01, 3.30763e-03, 1.28456e-02, 4.55814e-03, 0.0),
    6: (-10.0, -2.6476e-01, 1.09387e-01, -1.10983e-01, 7.63643e-02, -2.78022e-02, -3.0565e-03, 0.0),
    7: (3.0, -2.88655e-01, 2.06577e-01, -1.14121e-01, 6.38981e-02, -4.15652e-03, -3.18479e-03, 0.0),
    8: (-10.0, -1.99351e-01, 9.04463e-02, 6.42415e-03, -1.98659e-02, 6.36393e-03, -8.91854e-04, 0.0),
    9: (-0.777239, 1.31863e-01, -4.07443e-02, 3.41444e-02, -1.12072e-02, 1.1863e-03, -1.11082e-05, 0.0),
    10: (-1.74422, 1.0714e-01, -4.07625e-02, 7.94019e-03, -6.92061e-04, 3.43317e-05, -1.25917e-06, 2.2073e-07),
    11: (-1.0, -1.09835e-02, -5.76303e-03, 1.11725e-03, -3.86725e-05, -1.55123e-05, -3.97671e-07, 3.50127e-07),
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
