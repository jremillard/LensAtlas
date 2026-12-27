"""US8711492B2/embodiment-6: wide-angle lens, 6 elements, 2.66 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.66 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.053, 1.346, (1.713, 53.9)),  # 1
    (2.101, 1.907, None),
    (10.922, 3.895, (1.847, 23.8)),
    (7.979, 0.108, None),
    (0.0, 0.1, None),  # 5: stop
    (37.736, 1.557, (1.516, 64.1)),
    (-3.932, 0.1, None),
    (-78.125, 2.527, (1.729, 54.7)),
    (-4.94, 0.762, None),
    (16.905, 0.692, (1.847, 23.8)),  # 10
    (3.947, 0.01, None),
    (3.947, 2.718, (1.729, 54.7)),
    (-34.505, 1.2, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.5, None),  # 15
    (0.0, 0.55, (1.517, 64.2)),
    (0.0, 1.727, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (5.9878, 3.4568e-04, -5.3386e-06, -1.9124e-07, 3.6428e-09),
    2: (-0.24518, -1.7519e-03, 2.953e-04, 2.009e-06, -5.0397e-07),
    3: (-3.3545, -3.6517e-04, 3.5571e-05, 1.3231e-05, -2.6401e-06),
    4: (5.4478, 2.2137e-03, -4.2844e-04, -3.0429e-04, 2.5803e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
