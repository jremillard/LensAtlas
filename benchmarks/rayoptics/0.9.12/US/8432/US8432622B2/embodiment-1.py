"""US8432622B2/embodiment-1: wide-angle lens, 4 elements, 1.55 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.55 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.0762, 0.759, (1.514, 56.8)),  # 1
    (2.10392, 5.963, None),
    (0.0, 0.15, None),  # 3: stop
    (-10.0, 1.964, (1.543, 56.5)),
    (-0.93212, 0.356, None),  # 5
    (-2.36863, 0.5, (1.65, 21.4)),
    (2.0, 0.25, None),
    (4.3224, 1.8, (1.543, 56.5)),
    (-1.74118, 1.3, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.742, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.352591, -2.25021e-04, -8.54015e-05, 3.45667e-06, -5.60312e-08, 0.0),
    2: (-0.674486, 5.19502e-03, -9.91951e-04, 9.05206e-05, -8.42389e-06, 0.0),
    4: (3.0, -1.1071e-01, 2.27026e-01, -5.1827e-01, 3.58628e-01, 0.0),
    5: (-2.7683, -8.17732e-02, 3.11266e-02, -1.8095e-02, 4.3271e-03, 0.0),
    6: (-20.0, -2.96268e-02, 3.42145e-03, 4.23359e-03, -7.45529e-04, 0.0),
    7: (-9.15329, -9.87215e-03, 2.22056e-03, -5.69019e-04, 4.17867e-05, -1.64704e-06),
    8: (-2.17998, -1.88236e-03, 1.63832e-04, 1.04585e-04, 1.2668e-05, 0.0),
    9: (-1.03946, 1.50242e-02, -1.92394e-03, 6.5584e-04, 1.49573e-05, 5.08835e-06),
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
