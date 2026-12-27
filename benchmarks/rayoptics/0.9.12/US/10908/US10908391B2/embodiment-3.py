"""US10908391B2/embodiment-3: miniature camera lens, 4 elements, 1.82 mm, f/1.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 800.0
STOP = 1
EPD = 1.82 / 1.13

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.128, None),  # 1: stop
    (1.616, 0.483, (1.617, 23.5)),
    (4.279, 0.213, None),
    (6.859, 0.412, (1.617, 23.5)),
    (-2.981, -0.203, None),  # 5
    (0.0, 0.379, None),
    (-0.549, 0.259, (1.617, 23.5)),
    (-0.697, 0.03, None),
    (0.755, 0.329, (1.617, 23.5)),
    (0.816, 0.5, None),  # 10
    (0.0, 0.21, (1.508, 64.2)),
    (0.0, 0.313, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.538, 3.4465e-02, -1.0327e-01, -2.3089e-01, 5.119e-01, -6.3797e-01, 9.6238e-02, 0.0),
    3: (-0.32727, -1.9986e-01, -1.2856e-01, -6.9671e-01, 1.8689e+00, -1.7639e+00, 5.2487e-01, 0.0),
    4: (5.2683, -3.5267e-01, 7.1607e-02, -2.1467e+00, 6.3377e+00, -8.427e+00, 3.6892e+00, 0.0),
    5: (-2.3254, -1.7158e-01, -8.8779e-01, 5.1286e-01, 3.4558e+00, -5.5776e+00, 2.3144e+00, 0.0),
    7: (-1.1743, 1.8183e+00, -1.1593e+01, 4.401e+01, -9.7015e+01, 1.2881e+02, -9.3644e+01, 2.8316e+01),
    8: (-0.59418, 5.2592e-01, -1.1826e+00, 2.4903e+00, 5.0417e+00, -2.2058e+01, 2.6602e+01, -1.0507e+01),
    9: (-7.3567, 3.9642e-01, -2.2432e+00, 5.5166e+00, -8.6605e+00, 8.0194e+00, -4.0114e+00, 8.4088e-01),
    10: (-1.0, -7.5371e-01, 1.0268e+00, -1.3955e+00, 1.2296e+00, -6.4955e-01, 1.8367e-01, -2.1355e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
