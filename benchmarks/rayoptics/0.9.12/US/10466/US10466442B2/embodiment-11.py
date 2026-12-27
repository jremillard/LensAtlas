"""US10466442B2/embodiment-11: telephoto lens, 4 elements, 3.51 mm, f/2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 780.0
STOP = 1
EPD = 3.51 / 2.27

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.02, None),  # 1: stop
    (0.0, 0.338, (1.451, 67.8)),
    (0.0, 0.02, None),
    (0.0, 0.429, (1.508, 64.2)),
    (0.0, 0.104, None),  # 5
    (2.47, 0.78, (1.966, 25.5)),
    (8.444, 0.039, None),
    (0.893, 0.462, (1.634, 20.4)),
    (0.724, 0.71, None),
    (-1.442, 0.26, (1.634, 20.4)),  # 10
    (-2.525, 0.41, None),
    (-1.396, 0.59, (1.634, 20.4)),
    (-0.888, 0.26, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.74042, 8.8605e-02, 5.1599e-02, -4.1526e-02, 1.2006e-01, -1.9812e-01),
    9: (-1.2715, 2.7277e-01, -5.1685e-01, 2.0548e+00, -1.0372e+01, 1.0396e+01),
    10: (1.756, 3.6057e-01, -1.1735e+00, 1.0126e+01, -8.3069e+01, 1.4602e+02),
    11: (-99.0, 2.0717e-01, 5.3062e+00, -1.4663e+01, 3.3331e+01, -2.6725e+01),
    12: (-0.15505, 2.0516e-01, 5.4615e-01, 2.3283e-01, -5.9584e-01, 1.1704e-02),
    13: (-0.61244, -2.984e-02, -4.7154e-01, 2.097e+00, -4.135e+00, 3.0392e+00),
}  # fmt: skip

ELEMENTS = {1: 6, 2: 8, 3: 10, 4: 12}  # number: front surface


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
