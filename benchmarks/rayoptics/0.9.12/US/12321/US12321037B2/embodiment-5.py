"""US12321037B2/embodiment-5: wide-angle lens, 5 elements, 0.96 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.96 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.0, 1.25, (1.773, 49.62)),  # 1
    (3.285, 2.003, None),
    (13.31, 0.75, (1.545, 56)),
    (1.662, 1.465, None),
    (-50.0, 2.8, (1.661, 20.37)),  # 5
    (-4.17, 2.462, None),
    (0.0, 0.5, None),  # 7: stop
    (3.11, 1.804, (1.589, 61.15)),
    (-1.638, 0.1, None),
    (-1.873, 1.365, (1.661, 20.37)),  # 10
    (-3.905, 0.4, None),
    (0.0, 0.4, (1.523, 55)),
    (0.0, 1.075, None),
    (0.0, 0.4, (1.523, 55)),
    (0.0, 0.125, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (10.8, -1.2e-03, -5.74e-04, 3.82e-05, -1.11e-06),
    4: (-0.687, -2.39e-02, 3.47e-04, -5.19e-04, 4.64e-05),
    5: (99.9, -1.33e-02, 2.15e-03, -3.67e-04, 3.15e-05),
    6: (-0.0143, -1.06e-03, 8.34e-04, -1.1e-04, 7.82e-06),
    8: (0.0, -6.27e-03, -7.86e-03, 0.0, 0.0),
    9: (0.0, 8.93e-03, 2.29e-02, 0.0, 0.0),
    10: (0.167, -1.25e-02, 2.74e-02, 1.39e-02, -4.95e-03),
    11: (0.0, 1.19e-02, 3.81e-03, 2.37e-03, 4.62e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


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
