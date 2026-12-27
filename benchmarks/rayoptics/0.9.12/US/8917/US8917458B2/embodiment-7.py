"""US8917458B2/embodiment-7: miniature camera lens, 5 elements, 2.9 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.9 / 2.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (2.01375, 0.413, (1.544, 55.9)),
    (-16.2396, 0.275, None),
    (-8.1011, 0.275, (1.64, 23.3)),
    (3.2993, 0.161, None),  # 5
    (8.6007, 0.585, (1.544, 55.9)),
    (-34.4019, 0.257, None),
    (3.4733, 0.384, (1.544, 55.9)),
    (-1.20037, 0.29, None),
    (6.6361, 0.33, (1.544, 55.9)),  # 10
    (0.82548, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.329, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-13.2734, 1.69567e-01, -3.11427e-01, 2.9387e-01, -6.8866e-01, -9.42319e-02, -1.65949e-02),
    3: (-1.0, -1.24375e-01, -2.45376e-01, 1.58758e-01, -7.38048e-01, -5.79924e-03, -6.6585e-02),
    4: (-1.0, -3.60877e-01, -7.44782e-02, -2.39893e-01, -6.55077e-01, 8.66233e-01, -2.28404e-01),
    5: (-32.3194, -1.36084e-01, -1.06581e-01, 2.33975e-01, -4.6572e-01, 3.59673e-01, -6.89099e-02),
    6: (3.0, -1.32001e-01, -7.46307e-02, 2.50051e-01, -3.66382e-01, 2.67513e-01, -5.17077e-02),
    7: (3.0, -3.65776e-01, -3.5673e-02, 1.50946e-01, -6.86193e-02, 3.67328e-02, 6.29146e-04),
    8: (-20.1134, -5.58356e-02, 3.39925e-02, -2.18167e-01, 3.09895e-01, -1.68266e-01, 3.14614e-02),
    9: (-6.06302, 9.05334e-02, 1.17492e-01, -1.36996e-01, 6.21067e-02, -1.72069e-02, 2.64393e-03),
    10: (-1.0, -1.96703e-01, 6.00724e-02, 3.08348e-02, -1.70339e-02, -4.06578e-03, 2.05999e-03),
    11: (-4.13645, -1.43775e-01, 6.4429e-02, -1.93125e-02, 3.446e-03, -5.44316e-04, 4.48724e-05),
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
