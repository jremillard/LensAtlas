"""US8842379B2/embodiment-7: wide-angle lens, 4 elements, 1.65 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.65 / 2.35

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.431, 0.458, (1.64, 23.3)),  # 1
    (1.167, 0.216, None),
    (0.0, 0.029, None),  # 3: stop
    (-74.237, 0.758, (1.544, 55.9)),
    (-0.625, 0.202, None),  # 5
    (-0.251, 0.23, (1.64, 23.3)),
    (-0.615, 0.052, None),
    (0.608, 0.614, (1.544, 55.9)),
    (54.713, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),  # 10
    (0.0, 0.533, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-10.844, 5.684e-01, -5.5062e-01, 7.6816e-01, -2.9983e-01, -6.3313e-02),
    2: (2.9343, 1.606e-01, -5.3901e-01, -2.2273e+00, -1.6346e+00, -2.1712e+01),
    4: (-50.0, -5.2604e-01, 2.5457e+00, -3.5186e+01, -5.6533e+00, 7.1115e+02),
    5: (-0.80894, -2.2791e-01, -3.907e-01, -2.7095e+00, 5.7128e+00, 6.0354e-06),
    6: (-2.0226, -1.4188e+00, 1.9489e+00, -7.0908e-01, 1.2382e+01, -1.7647e+01),
    7: (-0.76131, 3.8724e-01, -8.3592e-01, 1.9635e+00, -1.0249e+00, -3.0406e-02),
    8: (-7.356, 4.5043e-03, 2.1228e-02, -5.8452e-02, 1.8788e-02, -2.1417e-03),
    9: (75.0, 6.121e-02, 1.4928e-02, -6.8749e-02, 2.7937e-02, -3.767e-03),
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
