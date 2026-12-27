"""US9961244B2/embodiment-2: camera lens, 7 elements, 7.8 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 7.8 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (500.0, 0.8, (1.648, 33.8)),  # 1
    (6.79, 2.17, None),
    (11.849, 2.07, (1.804, 46.5)),
    (0.0, 1.29, None),
    (0.0, -0.78, None),  # 5: stop
    (6.429, 2.35, (1.729, 54.7)),
    (-99.548, 2.77, None),
    (-6.97, 0.8, (1.785, 25.7)),
    (5.498, 3.1, (1.804, 46.5)),
    (-7.261, 0.1, None),  # 10
    (6.437, 0.8, (1.639, 23.5)),
    (4.207, 0.632, None),
    (2.992, 0.8, (1.639, 23.5)),
    (3.147, 1.0, None),
    (0.0, 0.7, (1.517, 64.2)),  # 15
    (0.0, 0.853, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (-14.374, -6.862e-04, -1.0764e-03, -5.5923e-06, 1.7851e-05, -4.1626e-06, 2.6656e-07),
    12: (0.4447, -1.9747e-02, 1.385e-03, -2.9421e-04, 2.4304e-05, -7.095e-07, 6.1546e-20),
    13: (-4.1253, -9.6817e-03, -1.4403e-03, 2.6698e-04, -1.0006e-05, 4.0083e-15, 4.6237e-17),
    14: (-0.24137, -2.3908e-02, 2.1377e-04, 1.2391e-04, -7.6044e-06, -2.12e-17, -2.6657e-20),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 9, 6: 11, 7: 13}  # number: front surface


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
