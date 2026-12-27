"""US11262538B2/embodiment-6: miniature camera lens, 7 elements, 0.95 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.95 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.453, 1.01, (1.904, 31.4)),  # 1
    (3.221, 1.598, None),
    (4.529, 0.6, (1.544, 56)),
    (1.145, 1.672, None),
    (-2.366, 0.6, (1.544, 56)),  # 5
    (3.552, 0.04, None),
    (1.642, 1.447, (1.639, 23.5)),
    (-2.451, 0.35, None),
    (0.0, 0.12, None),  # 9: stop
    (5.415, 0.608, (1.639, 23.5)),  # 10
    (0.676, 0.03, (1.485, 53.2)),
    (0.594, 2.482, (1.544, 56)),
    (-1.759, 0.8, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.2, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.658, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-91.0, 2.5756e-03, 1.6755e-04, 5.0043e-06, 0.0),
    4: (-4.8376, 8.6193e-02, -3.2543e-02, 7.0724e-03, 0.0),
    5: (-3.3663, -9.0587e-02, 3.6234e-02, -4.6702e-03, 0.0),
    6: (-0.28032, -1.2485e-01, 3.3453e-02, -2.2316e-03, 0.0),
    7: (-3.447, -1.1196e-02, 9.572e-03, -3.2405e-03, 0.0),
    8: (-1.0039388, 1.2149e-01, -5.371e-02, 8.5247e-03, 0.0),
    10: (-9.4816, 9.2814e-02, -1.24e-01, 3.3452e-02, 2.3761e-02),
    11: (-2.0968, 1.5131e-01, -3.4859e-01, 1.6334e-01, -1.9811e-02),
    12: (-3.138, 5.4021e-01, -6.2414e-01, 2.3638e-01, -2.279e-02),
    13: (-2.1047, 1.473e-02, -3.264e-04, -5.0326e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 7: 12}  # number: front surface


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
