"""US12276777B2/embodiment-4: miniature camera lens, 7 elements, 1.98 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.98 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.192, 0.525, (1.804, 46.5)),  # 1
    (2.401, 1.496, None),
    (2.833, 0.494, (1.544, 56)),
    (1.253, 0.944, None),
    (4.821, 1.328, (1.904, 31.3)),  # 5
    (-9.3, 0.548, None),
    (0.0, 0.183, None),  # 7: stop
    (6.901, 1.145, (1.544, 56)),
    (-2.527, 0.17, None),
    (-14.351, 0.478, (1.671, 19.2)),  # 10
    (2.151, 0.172, None),
    (3.618, 1.459, (1.544, 56)),
    (-10.404, 1.084, None),
    (2.028, 1.125, (1.544, 56)),
    (3.781, 0.6, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.596, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.05, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-7.7957, -2.9281e-02, 4.9113e-03, 2.4239e-04, -2.7579e-04, 3.6149e-05, 1.8434e-06, -4.7988e-07),
    4: (-1.7429, -2.1142e-02, 1.6745e-02, -5.44e-03, 1.808e-03, -3.0708e-04, -1.1169e-05, 1.4977e-05),
    8: (-12.798, 2.0752e-02, -9.183e-03, 1.4493e-02, -4.4387e-03, -1.4906e-02, 1.4777e-02, -4.5638e-03),
    9: (-2.4123, -2.7662e-02, -6.4631e-03, 3.4828e-02, -3.066e-02, 4.2499e-03, 2.8664e-03, -9.098e-04),
    10: (98.625, -1.4141e-01, 4.62e-02, 1.0945e-02, -2.3103e-02, 9.3239e-03, -4.8444e-03, 1.5323e-03),
    11: (-4.9242, -6.6752e-02, 3.1579e-02, -6.2158e-03, -5.6672e-04, 2.744e-04, 2.5251e-05, -9.9767e-06),
    12: (-2.2507, -6.4702e-03, -1.1661e-02, 7.0677e-03, -1.7022e-03, 4.9833e-05, 4.5818e-05, -5.6187e-06),
    13: (4.096, -4.9892e-02, 2.0451e-02, -6.9261e-03, 1.2226e-03, -2.209e-05, -2.7136e-05, 3.2054e-06),
    14: (-3.4593, -1.6743e-03, -5.4844e-04, 1.1426e-04, -2.889e-05, 7.7543e-07, 4.182e-07, -2.9675e-08),
    15: (-0.36572, -1.9103e-02, 1.8e-03, -1.5891e-04, -5.407e-06, 1.6648e-06, -2.2953e-08, -4.8381e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
