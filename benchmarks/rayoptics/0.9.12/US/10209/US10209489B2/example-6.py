"""US10209489B2/example-6: miniature camera lens, 6 elements, 5.41 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.41 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.805, 0.79, (1.5348, 55.7)),  # 1: stop
    (-39.739, 0.06, None),
    (-35.053, 0.21, (1.6422, 22.4)),
    (4.349, 0.299, None),
    (465.673, 0.638, (1.5348, 55.7)),  # 5
    (-4.236, 0.255, None),
    (-2.015, 0.26, (1.5348, 55.7)),
    (-2.276, 0.759, None),
    (-13.366, 0.632, (1.6142, 25.6)),
    (-17.747, 0.358, None),  # 10
    (-2.625, 0.6, (1.5348, 55.7)),
    (-54.051, 0.1, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.633, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 6.466e-04, 8.169e-03, -6.569e-03, 4.473e-03, -2.516e-03, 1.39e-03, -3.046e-04),
    2: (0.0, -6.706e-02, 2.156e-01, -3.636e-01, 3.914e-01, -2.637e-01, 1.075e-01, -2.135e-02),
    3: (0.0, -1.424e-01, 3.341e-01, -4.461e-01, 3.716e-01, -1.621e-01, 2.896e-02, -1.791e-03),
    4: (0.0, -9.278e-02, 1.477e-01, -1.089e-01, 2.061e-02, 6.522e-02, -5.023e-02, 1.185e-02),
    5: (0.0, -6.342e-02, -8.307e-03, -2.529e-02, 5.36e-02, -4.185e-02, 2.471e-02, -8.001e-03),
    6: (0.0, -7.894e-02, 8.528e-03, -4.625e-02, -3.034e-03, 6.538e-02, -4.591e-02, 7.971e-03),
    7: (0.0, -4.189e-02, 1.152e-01, -1.653e-01, 1.238e-01, -3.416e-02, -1.86e-03, -1.049e-03),
    8: (0.0, 9.893e-03, 8.493e-02, -4.248e-02, 1.462e-02, -4.625e-03, 8.413e-04, 9.65e-06),
    9: (0.0, -1.242e-01, 1.031e-01, -5.508e-02, 1.186e-02, 4.091e-04, -9.043e-04, 1.649e-04),
    10: (0.0, -1.332e-01, 8.567e-02, -2.656e-02, 2.677e-03, 4.068e-04, -1.203e-04, 8.3e-06),
    11: (0.0, -6.851e-02, 3.892e-02, -7.508e-03, 7.403e-04, -1.111e-05, -6.429e-06, 6.158e-07),
    12: (0.0, -4.158e-03, -4.916e-03, 8.538e-04, -3.029e-05, -3.623e-06, 2.829e-07, -9.74e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11}  # number: front surface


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
