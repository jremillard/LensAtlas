"""US8724238B2/embodiment-1: miniature camera lens, 5 elements, 3.18 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.18 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.088, None),  # 1: stop
    (1.299, 0.568, (1.544, 55.9)),
    (-13.642, 0.089, None),
    (-17.323, 0.25, (1.65, 21.4)),
    (4.097, 0.257, None),  # 5
    (-2.335, 0.542, (1.544, 55.9)),
    (-0.719, 0.163, None),
    (-0.592, 0.256, (1.64, 23.3)),
    (-0.775, 0.395, None),
    (-0.992, 0.43, (1.535, 56.3)),  # 10
    (-13.736, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.197, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.007047, -2.2453e-02, 1.1095e-01, -6.3936e-01, 9.8832e-01, -6.1037e-01, -1.6699e+00, 0.0),
    3: (-1.0, -2.6083e-01, -3.8393e-02, -4.3291e-01, -4.383e-01, 1.2908e+00, -1.2066e+00, 0.0),
    4: (-1.0, -5.1336e-01, 4.0704e-01, -1.4142e+00, 1.4933e+00, 4.0778e-01, -4.7902e-01, 0.0),
    5: (0.54626, -3.454e-01, 3.1495e-01, -6.6282e-01, 1.1271e-01, 1.1102e+00, -9.8384e-01, 0.0),
    6: (2.495, -2.3916e-01, 2.7084e-01, 1.589e-01, -5.6087e-01, -1.2634e+00, 3.319e+00, -2.4223e+00),
    7: (-0.48961, 7.2839e-01, -1.6983e-01, 1.6416e-01, 3.8698e-01, -2.87e-01, 2.2753e-01, -1.8756e-02),
    8: (-2.1535, 7.5921e-01, -8.6759e-01, 7.864e-01, -6.2655e-01, 2.2195e-01, 1.9136e-01, -1.9645e-01),
    9: (-1.8928, 3.9005e-01, -2.744e-01, 1.8812e-01, 4.676e-02, -8.4179e-02, -4.6181e-02, 3.4305e-02),
    10: (-2.6868, -4.5202e-02, 1.0374e-01, -8.706e-02, 4.6668e-02, 2.3573e-02, -3.1052e-02, 7.4959e-03),
    11: (-1.0, -4.8247e-02, 4.4971e-02, -3.9045e-02, 1.405e-02, -1.5029e-03, -5.4187e-04, 1.4501e-04),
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
