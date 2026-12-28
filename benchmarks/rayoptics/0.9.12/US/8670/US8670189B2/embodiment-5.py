"""US8670189B2/embodiment-5: miniature camera lens, 4 elements, 2.76 mm, f/2.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.76 / 2.38

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.058, None),  # 1: stop
    (1.47971, 0.478, (1.544, 55.9)),
    (-23.066, 0.432, None),
    (-1.08158, 0.256, (1.634, 23.8)),
    (-2.59559, 0.22, None),  # 5
    (2.77778, 0.598, (1.544, 55.9)),
    (-1.14853, 0.07, None),
    (1.8735, 0.27, (1.634, 23.8)),
    (0.7069, 0.5, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.485, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.58176, -3.31918e-02, 1.88849e-01, -2.46261e+00, 6.79053e+00, -8.54046e+00, 0.0, 0.0),
    3: (-1.0, -2.55584e-01, -4.82076e-02, -1.47016e+00, 4.0283e+00, -4.20033e+00, 0.0, 0.0),
    4: (0.404558, -5.20958e-01, 7.22308e-01, 2.20292e+00, 6.98326e-01, -6.22777e+00, -7.79857e-01, 6.03233e+00),
    5: (4.6497, -6.77623e-01, 1.09765e+00, 1.26331e-01, 4.83474e-01, -1.79109e-01, -1.18633e+00, 4.65992e-01),
    6: (-2.91192, -1.32076e-01, 6.28249e-02, -1.28954e-02, -1.439e-02, 2.96171e-03, 7.17416e-03, -2.52067e-03),
    7: (-15.7224, 4.17956e-01, -4.58137e-01, 1.62644e-01, 3.85953e-03, -1.35248e-02, -3.76984e-03, 2.46792e-03),
    8: (-1.79598, -1.7617e-01, 9.22004e-02, -4.59993e-02, -1.16433e-02, 2.25143e-03, 1.70269e-03, 1.10643e-04),
    9: (-6.32205, -1.13682e-01, 6.60126e-02, -4.43086e-02, 7.17193e-03, 2.07002e-03, -8.68317e-04, 9.84146e-05),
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
