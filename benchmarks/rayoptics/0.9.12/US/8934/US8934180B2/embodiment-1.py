"""US8934180B2/embodiment-1: miniature camera lens, 5 elements, 2.04 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.04 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.026, None),  # 1: stop
    (1.43, 0.367, (1.544, 55.9)),
    (-4.888, 0.128, None),
    (-2.876, 0.342, (1.544, 55.9)),
    (-1.588, 0.138, None),  # 5
    (-0.735, 0.248, (1.64, 23.3)),
    (-1.706, 0.05, None),
    (-1.518, 0.269, (1.544, 55.9)),
    (-1.067, 0.03, None),
    (0.678, 0.437, (1.544, 55.9)),  # 10
    (0.576, 0.45, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.292, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-6.248, 9.0074e-02, -9.3179e-01, 1.0032e+00, -1.2715e+01, 1.5365e+00, -7.3228e+00, 0.0),
    3: (-1.0, -5.7561e-01, -1.4779e+00, 1.371e+00, -4.3851e+00, -1.33e+01, 1.3764e+01, 0.0),
    4: (4.2598, -6.4693e-01, 4.7392e-01, -1.4111e+01, 6.2086e+01, -1.574e+02, 1.5389e+02, 0.0),
    5: (-34.595, -1.3123e+00, 4.6237e-01, -1.3128e+00, 2.7877e+00, 8.4249e-01, -3.116e+00, 0.0),
    6: (-1.0544, -1.4946e+00, 2.94e+00, -1.5293e+00, 1.3343e+01, -3.3164e+01, 2.4959e+01, 0.0),
    7: (-1.2247, -9.8249e-01, 1.819e+00, -2.6683e-01, -6.6958e-01, 1.2714e+00, -5.0134e-01, 0.0),
    8: (-50.0, 1.6944e+00, -6.4711e+00, 1.5608e+01, -2.6525e+01, 2.5118e+01, -1.0092e+01, 0.0),
    9: (-1.4881, 1.7601e+00, -2.5667e+00, 1.0363e+00, 7.5558e-01, -1.0292e+00, 4.2377e-01, -5.4449e-02),
    10: (-2.0218, -1.0091e+00, 1.6247e+00, -1.8837e+00, 1.3356e+00, -5.4801e-01, 1.1989e-01, -1.0671e-02),
    11: (-3.522, -3.9179e-01, 4.8751e-01, -4.729e-01, 2.786e-01, -9.5102e-02, 1.6961e-02, -1.2321e-03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
