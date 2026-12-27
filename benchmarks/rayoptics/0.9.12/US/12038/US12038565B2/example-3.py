"""US12038565B2/example-3: camera lens, 7 elements, 4.05 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 4.05 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (670.0, 1.0, (1.639, 55.2)),  # 1
    (15.16, 0.71, None),
    (4.18, 1.46, (1.851, 40.1)),
    (5.24, 1.67, None),
    (-40.74, 1.0, (1.883, 40.8)),  # 5
    (4.57, 1.73, None),
    (14.62, 2.0, (1.654, 39.7)),
    (-5.03, 3.67, None),  # 8: stop
    (0.0, 0.1, None),
    (2223.65, 1.28, (1.487, 70.2)),  # 10
    (-2.28, 0.37, None),
    (-2.04, 0.5, (1.946, 18)),
    (-4.75, 1.34, None),
    (4.46, 2.63, (1.583, 59.5)),
    (-4.13, 0.3, None),  # 15
    (0.0, 0.65, (1.56, 56)),
    (0.0, 1.64, None),
    (0.0, 0.3, (1.5, 63)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.33e-03, -1.25e-04, 2.08e-06, -1.87e-08, 1.12e-10, -4.14e-13),
    2: (9.92365612, -7.55e-03, 1.66e-03, -1.3e-04, 6.27e-06, -1.99e-07, 3.14e-09),
    3: (-4.3820869, -3.68e-03, 1.08e-03, -4.38e-05, -1.77e-06, 9.82e-08, 0.0),
    14: (0.0, -5.98e-04, -1.39e-03, 2.02e-04, -1.9e-05, 7.65e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3}  # number: front surface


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
