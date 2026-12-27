"""US10816779B2/embodiment-3: miniature camera lens, 4 elements, 0.66 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.66 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-13.3003, 0.2, (1.62, 60.5)),  # 1
    (0.4649, 0.453, None),
    (0.7542, 0.7358, (1.73, 29)),
    (-1000.0, 0.3348, None),
    (0.0, 0.03, None),  # 5: stop
    (0.0, 0.237, (1.73, 29)),
    (-5.1326, 0.0565, None),
    (-1000.0, 0.5499, (1.62, 60.5)),
    (-0.7175, 0.245, None),
    (0.0, 0.21, (1.52, 64.2)),  # 10
    (0.0, 0.4603, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.7707, 2.7248e-02, -2.6552e-03, -1.7659e-04, 7.0355e-05),
    2: (-0.8772, -7.6623e-01, 3.4205e-01, -1.5399e-01, -4.3428e-03),
    3: (-0.8216, -2.2451e-01, -2.5472e-01, 2.9277e-01, -1.1426e-01),
    4: (-5.0, 3.3559e-02, -3.4016e-02, 6.7448e-02, -7.125e-02),
    7: (-5.9969, -3.3986e-01, 7.7215e+00, -7.274e+00, -8.8425e+01),
    8: (-7.5, -9.7503e-01, 5.9626e+00, -5.1273e+00, -2.0372e+01),
    9: (0.0702, 3.0213e-01, 7.1026e-01, -3.0974e+00, 8.0004e+00),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
