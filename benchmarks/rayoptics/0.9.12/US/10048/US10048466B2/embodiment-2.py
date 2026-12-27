"""US10048466B2/embodiment-2: wide-angle lens, 6 elements, 2.46 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.46 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-63.654, 1.63, (1.729, 54.5)),  # 1
    (3.674, 4.841, None),
    (-46.117, 2.373, (1.634, 23.8)),
    (21.681, 0.1, None),
    (6.513, 4.0, (1.847, 23.8)),  # 5
    (6.093, 0.143, None),
    (0.0, 0.1, None),  # 7: stop
    (6.291, 2.273, (1.754, 52.3)),
    (-11.24, 0.1, None),
    (4.871, 3.147, (1.62, 60.3)),  # 10
    (-4.953, 0.114, None),
    (-5.253, 0.6, (1.66, 20.4)),
    (15.034, 1.23, None),
    (0.0, 0.85, (1.517, 64.2)),
    (0.0, 1.61, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-20.0, 3.5315e-04, -2.1072e-06, 0.0),
    2: (0.027145, -8.2479e-04, -2.297e-05, 0.0),
    3: (10.0, -7.5376e-04, 1.571e-05, -9.9717e-06),
    4: (-20.0, 1.1516e-03, 3.4379e-05, 1.2408e-05),
    12: (2.0434, -2.1845e-03, 3.6623e-04, 0.0),
    13: (-9.6758, 2.4897e-03, 4.2348e-04, -8.4241e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
