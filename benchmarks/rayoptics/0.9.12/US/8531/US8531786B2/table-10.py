"""US8531786B2/table-10: miniature camera lens, 5 elements, 3 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.7408, 0.843, (1.544, 55.9)),  # 1
    (-1.5293, -0.088, None),
    (0.0, 0.126, None),  # 3: stop
    (4.2277, 0.256, (1.65, 21.4)),
    (1.63187, 0.501, None),  # 5
    (-27.7778, 0.294, (1.65, 21.4)),
    (9.5461, 0.132, None),
    (-4.7939, 0.807, (1.544, 55.9)),
    (-0.71604, 0.183, None),
    (-46.938, 0.398, (1.53, 55.8)),  # 10
    (0.77855, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.338, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-143.485, 7.02403e-02, -2.56188e-01, 2.39831e-01, -1.51837e-01, 4.86385e-02, -2.53323e-02),
    2: (-12.4769, -1.04406e-01, -9.41948e-02, 2.5036e-01, -1.91942e-01, -8.08693e-02, 9.9892e-03),
    4: (-8.57062, 4.17329e-03, -8.72953e-02, 2.54476e-01, -6.74209e-01, 8.272e-01, -3.88301e-01),
    5: (-14.5624, -2.89393e-02, 9.5591e-03, -8.37638e-02, -2.43424e-01, 3.71523e-01, -1.46767e-01),
    6: (-1.0, -3.02041e-01, -1.46985e-01, 4.30998e-01, -3.56085e-01, 1.69578e-01, -7.81456e-05),
    7: (-1.0, -1.94948e-01, -6.25439e-02, 1.49949e-01, -6.07251e-02, 4.35824e-02, -8.37219e-03),
    8: (12.6186, 5.85946e-02, 6.25502e-02, -2.17264e-01, 3.00952e-01, -1.73183e-01, 3.69773e-02),
    9: (-3.4091, -1.53074e-01, 1.80218e-01, -1.15799e-01, 6.74532e-02, -1.75116e-02, 1.83301e-04),
    10: (-1.0, -4.82332e-02, -6.3024e-02, 4.2571e-02, -5.26664e-03, -2.04721e-03, 3.86326e-04),
    11: (-5.79898, -8.26518e-02, 2.70388e-02, -9.74785e-03, 2.57173e-03, -4.43064e-04, 2.97028e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
