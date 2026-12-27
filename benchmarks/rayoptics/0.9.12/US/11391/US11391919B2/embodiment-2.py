"""US11391919B2/embodiment-2: telephoto lens, 6 elements, 14.46 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 14.46 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.336, None),  # 1
    (3.267, 2.321, (1.545, 56.1)),
    (-40.351, 0.037, None),
    (-19.995, 0.419, (1.584, 28.2)),
    (12.262, 0.343, None),  # 5
    (7.598, 0.325, (1.693, 33.7)),
    (2.569, 0.354, None),
    (0.0, 0.035, None),  # 8: stop
    (4.899, 1.213, (1.633, 63.8)),
    (-19.252, 0.476, None),  # 10
    (-5.511, 0.34, (1.607, 26.6)),
    (7.847, 0.116, None),
    (0.0, -0.066, None),
    (6.439, 1.505, (1.705, 14)),
    (100.0, 3.0, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 2.951, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.43687, 1.2861e-03, 9.7991e-05, 3.3298e-05, -1.0621e-05, 2.3848e-06, -2.5261e-07, 1.3e-08),
    3: (-98.208, 7.4365e-03, -4.9633e-03, 1.8372e-03, -2.0033e-04, -3.7726e-05, 1.1111e-05, -7.3619e-07),
    4: (68.316, 3.7264e-02, -2.5603e-02, 1.0823e-02, -2.6271e-03, 3.598e-04, -2.5488e-05, 7.9267e-07),
    5: (23.288, 5.2146e-02, -4.2342e-02, 1.698e-02, -3.4882e-03, 1.1183e-04, 6.6378e-05, -6.7601e-06),
    6: (-69.391, -3.3764e-02, -5.4477e-03, 1.172e-02, -4.9924e-03, 9.4929e-04, -7.29e-05, 8.2725e-07),
    7: (-7.3091, -4.721e-02, 1.5953e-02, 1.9524e-03, -2.2082e-03, 6.0401e-04, -6.0875e-05, 0.0),
    9: (-20.499, 1.7174e-02, -5.6438e-03, 2.4385e-03, -2.5765e-04, 9.1168e-06, 0.0, 0.0),
    10: (-97.502, 2.4287e-02, -1.248e-02, 2.5987e-04, 9.6057e-04, -2.4334e-04, 0.0, 0.0),
    11: (-54.576, -8.0532e-03, -2.79e-02, 1.9054e-03, 3.9399e-03, -1.9842e-03, 3.3133e-04, 0.0),
    12: (14.76, -2.1698e-02, 5.8186e-03, -1.4195e-02, 7.9878e-03, -1.8092e-03, 1.6108e-04, 0.0),
    14: (-30.884, -2.2221e-02, 3.5844e-02, -2.709e-02, 1.0811e-02, -2.1549e-03, 1.7274e-04, 0.0),
    15: (-88.749, -5.5591e-03, 1.6928e-03, 3.5964e-05, -2.8132e-04, 1.3091e-04, -2.7485e-05, 2.2218e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 14}  # number: front surface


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
