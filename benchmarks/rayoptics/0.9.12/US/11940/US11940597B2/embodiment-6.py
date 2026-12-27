"""US11940597B2/embodiment-6: telephoto lens, 4 elements, 19.65 mm, f/3.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 19.65 / 3.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.948, 2.357, (1.544, 56)),  # 1
    (-13.279, 0.05, None),
    (-19.41, 1.346, (1.639, 23.5)),
    (14.576, 0.22, None),
    (0.0, 6.096, None),  # 5: stop
    (9.369, 2.049, (1.686, 18.4)),
    (79.914, 3.83, None),
    (-38.844, 0.622, (1.704, 14)),
    (9.465, 4.0, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.676, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.59507, -8.8785e-06, 3.3324e-06, -1.7636e-06, -5.8212e-08, 6.7254e-08, -8.4833e-09, 3.3037e-10),
    2: (0.0, 2.6045e-04, 5.8615e-05, -3.5778e-05, 7.425e-06, -7.5316e-08, -1.17e-07, 8.5548e-09),
    3: (0.0, -1.673e-03, 1.319e-04, -1.0591e-05, -3.9711e-07, 1.0763e-06, -2.0899e-07, 1.18e-08),
    4: (-32.707, -7.7081e-04, -4.0313e-06, 4.1554e-05, -1.4088e-05, 2.6805e-06, -2.7661e-07, 1.1878e-08),
    6: (0.0, -7.304e-04, -8.0747e-06, 1.0747e-06, -5.6075e-07, 9.9569e-08, -8.7297e-09, 2.8394e-10),
    7: (0.0, -1.1632e-03, 4.4633e-06, -4.2799e-07, -4.1366e-07, 1.0149e-07, -1.0262e-08, 3.652e-10),
    8: (0.0, -1.6055e-02, 1.7845e-03, -1.6293e-04, 9.9086e-06, 1.8061e-07, -8.3706e-08, 4.0992e-09),
    9: (0.0, -1.5543e-02, 2.2583e-03, -2.8613e-04, 3.0567e-05, -2.3232e-06, 1.0464e-07, -2.0767e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
