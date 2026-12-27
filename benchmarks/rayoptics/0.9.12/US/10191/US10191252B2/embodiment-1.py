"""US10191252B2/embodiment-1: miniature camera lens, 8 elements, 3.41 mm, f/1.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.41 / 1.92

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.245, None),  # 1: stop
    (1.812, 0.414, (1.545, 56.1)),
    (4.456, 0.076, None),
    (2.156, 0.258, (1.544, 56)),
    (2.233, 0.271, None),  # 5
    (40.045, 0.487, (1.544, 56)),
    (-0.872, 0.01, (1.485, 53.2)),
    (-2.781, 0.308, (1.66, 20.4)),
    (-62.299, 0.119, None),
    (-1.88, 0.3, (1.66, 20.4)),  # 10
    (-2.212, 0.05, None),
    (2.256, 0.633, (1.544, 56)),
    (-40.236, 0.58, None),
    (254.977, 0.4, (1.544, 56)),
    (1.518, 0.31, None),  # 15
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.184, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.057563, 2.4567e-03, 3.5102e-02, -5.4537e-02, 8.8549e-02, -4.3426e-03, -8.9594e-02, 7.2303e-02),
    3: (-30.0, -1.3326e-01, 3.5888e-01, -4.7213e-01, 3.6413e-01, 6.6807e-02, -3.5438e-01, 2.169e-01),
    4: (-2.8798, -2.669e-01, 4.0703e-01, -5.6426e-01, 7.1248e-01, -8.2062e-01, 5.8466e-01, -1.951e-01),
    5: (-4.2256, -1.1808e-01, -3.1635e-02, 1.5653e-01, -3.9965e-01, 3.1241e-01, -1.5505e-01, 5.5327e-02),
    6: (-1.0, -7.8258e-02, -5.2503e-02, -8.3933e-02, 5.9652e-02, -6.3434e-02, 2.0383e-02, 3.4262e-02),
    7: (-1.9295, 9.7786e-01, -3.2991e+00, 9.6664e+00, -2.1661e+01, 2.7621e+01, -1.7479e+01, 4.2767e+00),
    8: (5.5633, -1.225e-01, -1.3752e-01, 1.2267e-01, 8.6913e-03, -8.5416e-03, 3.1313e-02, 2.9445e-03),
    9: (-30.0, -1.0034e-01, 4.9295e-02, -1.4649e-01, 2.5432e-01, -2.4043e-01, 1.1047e-01, -1.6669e-02),
    10: (-14.701, 2.3152e-02, 7.1143e-02, -9.0849e-03, -2.3184e-02, 1.8757e-03, 7.4484e-03, -2.6964e-03),
    11: (-0.30654, -6.5414e-03, 9.4122e-02, 1.4319e-02, -1.7969e-02, -3.2442e-03, 1.8759e-03, 0.0),
    12: (-20.856, 8.2505e-03, -4.4789e-02, 2.075e-02, -4.055e-04, -9.1777e-03, 4.8224e-03, -8.4506e-04),
    13: (0.0, 7.0068e-02, -1.149e-01, 7.8199e-02, -3.7643e-02, 1.1666e-02, -2.062e-03, 1.566e-04),
    14: (3.6968, -3.0897e-01, 2.0946e-01, -1.6593e-01, 8.8796e-02, -2.4819e-02, 3.417e-03, -1.8536e-04),
    15: (-7.2959, -1.3584e-01, 8.5897e-02, -4.344e-02, 1.3259e-02, -2.31e-03, 2.1282e-04, -8.1015e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 5: 8, 6: 10, 7: 12, 8: 14}  # number: front surface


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
