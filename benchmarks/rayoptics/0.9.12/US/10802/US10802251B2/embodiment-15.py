"""US10802251B2/embodiment-15: camera lens, 5 elements, 10.69 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 10.69 / 2.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 5.3, (2, 25.5)),  # 1
    (0.0, 1.27, None),
    (0.0, -0.438, None),  # 3: stop
    (3.746, 2.0, (1.545, 56)),
    (-3.795, 0.114, None),  # 5
    (-2.459, 1.73, (1.584, 28.2)),
    (11.587, 0.05, None),
    (3.231, 1.22, (1.66, 20.4)),
    (3.2, 0.246, None),
    (0.0, -0.004, None),  # 10
    (4.741, 0.446, (1.66, 20.4)),
    (29.839, 0.529, None),
    (-15.493, 0.37, (1.639, 23.3)),
    (12.856, 1.5, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 2.714, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (0.17159, -2.2497e-03, -1.5827e-03, 9.0659e-04, -4.1116e-04, 8.544e-05, -7.5997e-06, 0.0),
    5: (-1.7781, 2.1936e-02, -9.1768e-03, 3.8455e-03, -1.251e-03, 1.9832e-04, -1.408e-05, 0.0),
    6: (-1.531, 5.4734e-02, -2.3411e-02, 9.7603e-03, -2.9355e-03, 5.0219e-04, -4.0004e-05, 0.0),
    7: (35.488, 5.3705e-02, -5.1566e-02, 1.9234e-02, -1.2649e-03, -8.3305e-04, 1.2586e-04, 0.0),
    8: (-0.16212, 1.0029e-02, -2.8115e-02, 7.7125e-03, 2.4667e-03, -1.3739e-03, 1.598e-04, 0.0),
    9: (0.78454, -8.8203e-02, 4.5889e-02, -1.6583e-02, 1.768e-03, -3.1245e-04, 3.129e-04, 0.0),
    11: (4.2381, -1.0592e-01, 6.5911e-02, -2.4699e-02, 3.5019e-02, -3.9596e-02, 1.6949e-02, -2.4273e-03),
    12: (-84.098, -5.4045e-02, 5.7905e-02, -4.0434e-02, 6.463e-02, -5.9715e-02, 2.3317e-02, -3.2277e-03),
    13: (-6.6161, -9.594e-02, 4.6098e-02, -3.6503e-02, 4.5441e-02, -3.5591e-02, 1.2779e-02, -1.6687e-03),
    14: (49.612, -7.4957e-02, 2.0969e-02, 5.0128e-04, -4.6583e-03, 1.36e-03, 1.4087e-05, -3.6095e-05),
}  # fmt: skip

ELEMENTS = {1: 4, 2: 6, 3: 8, 4: 11, 5: 13}  # number: front surface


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
