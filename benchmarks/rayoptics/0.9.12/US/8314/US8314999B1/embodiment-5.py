"""US8314999B1/embodiment-5: miniature camera lens, 4 elements, 3.81 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.81 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.65505, 0.489, (1.544, 55.9)),  # 1
    (-10.2294, -0.051, None),
    (0.0, 0.121, None),  # 3: stop
    (-32.5126, 0.647, (1.634, 23.8)),
    (3.6674, 0.709, None),  # 5
    (3.3388, 0.623, (1.535, 56.3)),
    (1.55991, 0.213, None),
    (1.07299, 0.559, (1.535, 56.3)),
    (1.25813, 0.5, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.283, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.66053, 1.16596e-01, -1.86337e-01, 5.46361e-02, -3.22587e-01, 2.07018e-01, 2.03629e-01, -2.63352e-01),
    2: (-1.0, -2.85751e-01, 2.5876e-01, -9.61668e-02, -2.08198e-01, 1.5427e-01, 2.88082e-01, -4.90837e-01),
    4: (-1.0, -2.00175e-01, 3.69298e-01, -4.28393e-02, 7.68049e-02, -3.66015e-01, 1.52527e-01, 2.26006e-01),
    5: (2.75207, -1.3375e-02, 1.50087e-01, -8.68491e-02, 6.21774e-02, 1.99316e-02, 2.37016e-01, -3.35059e-01),
    6: (0.942173, -1.15133e-01, 8.235e-03, 6.83916e-03, -2.2043e-02, 0.0, 0.0, 0.0),
    7: (-14.5366, -8.57289e-02, 4.17467e-02, -2.64903e-02, 1.14233e-03, 2.48691e-03, -5.69989e-04, 0.0),
    8: (-0.949145, -5.81915e-01, 4.73618e-01, -3.34083e-01, 1.26426e-01, -2.00403e-02, 6.71976e-04, 0.0),
    9: (-0.919058, -3.65967e-01, 2.26359e-01, -1.13255e-01, 3.10026e-02, -3.91859e-03, 1.59004e-04, 0.0),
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
