"""US8314999B1/embodiment-2: miniature camera lens, 4 elements, 3.65 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.65 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.144, None),  # 1: stop
    (1.2814, 0.498, (1.544, 55.9)),
    (11.4427, 0.054, None),
    (13.461, 0.471, (1.632, 23.4)),
    (2.97447, 0.737, None),  # 5
    (9.4073, 0.568, (1.53, 55.8)),
    (1.69384, 0.072, None),
    (1.07242, 0.566, (1.53, 55.8)),
    (1.48326, 0.5, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.242, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.8009, 1.88836e-01, -1.04125e-01, -8.60084e-02, -1.61981e-01, 6.21719e-01, -9.16013e-01, -2.07307e-01),
    3: (0.0, -3.50249e-01, 2.28463e-01, 2.15337e-02, -2.63185e-01, 2.90649e-02, 5.68586e-03, -6.19937e-01),
    4: (-1.0, -2.99084e-01, 3.77477e-01, -6.0637e-02, 2.1146e-01, -1.06545e-01, -9.99343e-01, 8.38411e-01),
    5: (4.68521, 7.90977e-03, 1.65254e-01, 2.02882e-01, -2.8092e-01, -2.59201e-01, 1.81586e+00, -1.65088e+00),
    6: (-1.0, 4.65319e-02, -4.06928e-01, 4.88437e-01, -3.00572e-01, 3.83779e-02, 4.96911e-03, 0.0),
    7: (-8.80591, -1.12317e-01, 6.98256e-02, -5.18286e-02, 1.84513e-02, -4.07439e-03, 4.09964e-04, 0.0),
    8: (-0.668461, -6.2767e-01, 5.18664e-01, -3.44006e-01, 1.22913e-01, -2.0952e-02, 1.25752e-03, 0.0),
    9: (-0.820325, -3.45406e-01, 2.1704e-01, -1.07206e-01, 2.9137e-02, -4.1253e-03, 2.62729e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
