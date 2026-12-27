"""US12181730B2/embodiment-8: telephoto lens, 5 elements, 11.91 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 11.91 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.961, 2.033, (1.544, 56)),  # 1
    (-6.16, 0.058, None),
    (17.431, 0.554, (1.575, 32.1)),
    (2.828, 0.341, None),
    (0.0, 0.239, None),  # 5: stop
    (-4.318, 0.653, (1.566, 37.4)),
    (-6.378, 1.263, None),
    (4.524, 1.49, (1.544, 56)),
    (28.246, 0.217, None),
    (0.0, -0.173, None),  # 10
    (2.341, 0.538, (1.544, 56)),
    (1.79, 1.68, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 4.395, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.2097, -5.6927e-04, -1.3491e-04, -3.5116e-07, -3.7078e-06, 0.0, 0.0, 0.0),
    2: (0.0, 1.0332e-02, -8.4497e-04, -3.2973e-04, 7.5742e-05, -4.764e-06, 0.0, 0.0),
    3: (-79.831, -3.2838e-02, 1.2478e-02, -3.3249e-03, 5.0913e-04, -3.489e-05, 6.104e-07, 0.0),
    4: (-0.71938, -5.6921e-02, 1.7599e-02, -4.4376e-03, 1.0187e-03, -1.8902e-04, 1.7025e-05, 0.0),
    6: (0.0, 2.1525e-02, -4.6745e-04, -5.016e-04, 3.6191e-04, -1.2059e-04, 1.3519e-05, 0.0),
    7: (-15.919, 1.2423e-02, 2.2673e-04, -6.8643e-04, 1.7051e-04, -2.0935e-05, 9.0723e-07, 0.0),
    8: (2.7854, 4.8475e-03, -5.5975e-03, 1.3182e-03, -3.5455e-04, 5.8574e-05, -4.2658e-06, -4.714e-07),
    9: (0.0, -1.9099e-02, 6.5579e-03, -3.0939e-03, 1.197e-03, -2.864e-04, 2.4865e-05, 0.0),
    11: (0.14988, -8.0298e-02, 4.0774e-03, 1.751e-03, 2.758e-04, -5.5274e-04, 1.4192e-04, -1.308e-05),
    12: (-1.0434, -5.1709e-02, -3.2764e-03, 1.0286e-02, -4.5824e-03, 9.501e-04, -8.079e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11}  # number: front surface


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
