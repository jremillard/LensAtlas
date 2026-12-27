"""US11106012B2/embodiment-4: wide-angle lens, 6 elements, 1.82 mm, f/2.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.82 / 2.56

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-3.511, 0.926, (1.544, 55.9)),  # 1
    (16.916, 0.754, None),
    (0.0, 0.35, (1.7, 15.5)),
    (19.975, 0.012, None),
    (0.0, 0.038, None),  # 5: stop
    (2.493, 0.509, (1.544, 55.9)),
    (-1.373, -0.01, None),
    (0.0, 0.311, None),
    (2.731, 0.2, (1.68, 18.4)),
    (1.764, 0.527, None),  # 10
    (-1.821, 0.854, (1.544, 55.9)),
    (-0.744, 0.03, None),
    (1.064, 0.3, (1.68, 18.4)),
    (0.552, 0.4, None),
    (0.0, 0.145, (1.517, 64.2)),  # 15
    (0.0, 0.332, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.95074, 1.2162e-01, -5.1569e-02, 2.0826e-02, -5.9507e-03, 1.1106e-03, -1.2033e-04, 5.715e-06),
    2: (-34.437, 1.8944e-01, 9.6865e-02, -4.2892e-01, 9.0747e-01, -9.6078e-01, 5.5727e-01, -1.2691e-01),
    3: (0.0, -8.3513e-02, -1.1921e-01, -7.028e-01, 5.1768e+00, -2.0263e+01, 3.8147e+01, -2.8445e+01),
    4: (-47.177, -1.6676e-02, -5.282e-01, 4.1539e+00, -3.0567e+01, 1.4091e+02, -3.5455e+02, 3.7335e+02),
    6: (11.892, -4.867e-02, -2.8318e-01, -3.2834e-01, 2.349e+00, -9.0606e+00, 1.4826e+01, -1.6778e+01),
    7: (-0.18273, -1.7201e-02, -8.1363e-03, 2.2435e-01, -2.78e-01, -3.2187e+00, 9.601e+00, -8.884e+00),
    9: (-3.4374, -3.0048e-01, 1.4205e-01, -4.2311e-01, 1.0106e+00, -1.876e+00, 1.6249e+00, -6.6162e-01),
    10: (-1.3747, -2.1804e-01, 6.0764e-02, 1.2602e-01, -2.2973e-01, 1.5099e-01, -3.3573e-02, -1.6414e-03),
    11: (0.47253, 1.6517e-01, -2.5376e-01, 3.0934e-01, -1.3986e-01, 8.4487e-03, 1.3094e-02, -2.9315e-03),
    12: (-1.3464, 2.9056e-01, -4.1808e-01, 2.4492e-01, 1.094e-02, -7.2512e-02, 3.0155e-02, -4.0107e-03),
    13: (-12.582, -1.1967e-01, -1.5207e-01, 1.7853e-01, -9.1951e-02, 2.625e-02, -3.8951e-03, 2.328e-04),
    14: (-4.279, -1.9157e-01, 1.0042e-01, -3.5273e-02, 6.8245e-03, -5.7957e-04, -1.615e-05, 4.4574e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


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
