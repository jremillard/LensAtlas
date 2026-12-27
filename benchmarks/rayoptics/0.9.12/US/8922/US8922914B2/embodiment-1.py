"""US8922914B2/embodiment-1: miniature camera lens, 4 elements, 1.45 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.45 / 2.04

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.029, None),  # 1: stop
    (1.199, 0.352, (1.544, 55.9)),
    (-3.621, 0.123, None),
    (-6.81, 0.2, (1.64, 23.3)),
    (2.899, 0.087, None),  # 5
    (-0.8, 0.373, (1.544, 55.9)),
    (-0.361, 0.025, None),
    (0.666, 0.2, (1.544, 55.9)),
    (0.315, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.254, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.859, -1.6876e-01, -3.1097e+00, 1.5953e+01, -1.3186e+02, 0.0, 0.0, 0.0),
    3: (55.692, -1.848e+00, -2.2105e+00, 1.4446e+01, -3.3285e+01, 0.0, 0.0, 0.0),
    4: (16.995, -3.2421e+00, -1.2154e+01, 6.9511e+01, 6.3727e+01, -4.4086e+02, 0.0, 0.0),
    5: (-44.3, -5.3216e-02, -1.0599e+01, 5.1286e+01, -1.0342e+02, 5.4141e+01, 0.0, 0.0),
    6: (0.68903, 3.1014e+00, -3.1879e+00, -1.2125e+02, 1.0565e+03, -3.661e+03, 6.0601e+03, -3.9956e+03),
    7: (-3.9294, -2.757e+00, 1.055e+01, 1.1309e+01, -4.4497e+02, 2.2991e+03, -4.4517e+03, 2.9152e+03),
    8: (-2.875, -2.1465e+00, 7.9566e+00, -3.4378e+01, 1.0607e+02, -1.9155e+02, 1.8003e+02, -6.763e+01),
    9: (-4.2314, -7.7737e-01, 7.3126e-01, -3.5669e-01, 2.5075e-01, -7.3466e-01, 5.7981e-01, -9.2855e-02),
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
