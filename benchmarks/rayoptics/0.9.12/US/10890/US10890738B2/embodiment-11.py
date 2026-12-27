"""US10890738B2/embodiment-11: miniature camera lens, 5 elements, 5.55 mm, f/2.53. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.55 / 2.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.526, None),  # 1: stop
    (1.335, 0.623, (1.58, 59)),
    (4.18, 0.073, None),
    (8.21, 0.151, (1.71, 16.6)),
    (8.965, 0.495, None),  # 5
    (0.0, 0.084, None),
    (-2.726, 0.177, (1.71, 16.6)),
    (-17.306, 1.271, None),
    (-7.896, 0.554, (1.71, 16.6)),
    (-2.685, 0.082, None),  # 10
    (-2.106, 0.2, (1.58, 59)),
    (-22.972, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.526, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (0.0471, -8.8625e-03, 2.7447e-02, -9.2886e-02, 1.6449e-01, -1.9694e-01, 1.1802e-01, -3.2265e-02, 0.0),
    3: (0.0, -6.4469e-02, 3.9057e-01, -7.588e-01, 6.9336e-01, -3.444e-01, 7.4453e-02, 0.0, 0.0),
    4: (0.0, -6.2768e-02, 7.369e-01, -1.506e+00, 1.965e+00, -1.3453e+00, 3.548e-01, 0.0, 0.0),
    5: (81.463, -7.2559e-03, 5.0084e-01, -1.0294e+00, 1.5507e+00, -9.3704e-01, 2.4094e-02, 0.0, 0.0),
    7: (-25.836, 1.3192e-01, 1.8149e-01, -8.7575e-01, 1.2699e+00, -9.8569e-01, 0.0, 0.0, 0.0),
    8: (0.0, 3.4561e-01, 1.3976e-01, -1.1053e+00, 2.6909e+00, -3.4919e+00, 1.7307e+00, 0.0, 0.0),
    9: (-41.415, 1.2649e-03, -9.2781e-02, 5.4449e-02, -1.3061e-03, -1.1733e-02, 6.3417e-03, -1.1214e-03, 0.0),
    10: (-0.78349, 7.9727e-02, -2.4768e-01, 2.435e-01, -1.1204e-01, 1.2096e-02, 6.7742e-03, -1.5595e-03, 0.0),
    11: (-1.0, -1.3576e-01, 1.787e-01, -2.3827e-02, -9.0858e-02, 7.778e-02, -3.1853e-02, 7.2053e-03, -7.0133e-04),
    12: (0.0, -2.4868e-01, 4.0617e-01, -3.4732e-01, 1.7419e-01, -5.4075e-02, 1.0123e-02, -1.0474e-03, 4.7083e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
