"""US10816757B2/embodiment-4: camera lens, 5 elements, 5.607 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.607 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.54684166, 3.462, (1.76181, 26.5988)),  # 1
    (3.365666076, 2.897, None),
    (4.540137658, 2.899, (1.788, 47.4726)),
    (-42.08400044, 0.205, None),
    (0.0, 1.571, None),  # 5: stop
    (-2.716129422, 1.481, (1.5112, 56.8)),
    (-2.799480052, 0.2, None),
    (5.808840913, 3.523, (1.66672, 48.4005)),
    (-4.168999147, 0.001, None),
    (-4.168999147, 1.86, (1.92285, 18.8915)),  # 10
    (17.58035607, 0.401, None),
    (0.0, 0.61, None),
    (0.0, 0.889, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0, 4.782199e-04, 1.063728e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 6.522352e-04, 5.925744e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-2.09379, 1.517528e-02, -6.544566e-02, 7.18485e-02, -4.315758e-02, 1.414412e-02, -2.376358e-03, 1.587262e-04),
    7: (-1.2098885, 6.351218e-03, -5.690997e-03, 3.039744e-03, -9.817291e-04, 1.88715e-04, -1.935029e-05, 8.082645e-07),
    8: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
