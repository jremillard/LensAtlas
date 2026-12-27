"""US8514501B2/table-6: miniature camera lens, 5 elements, 3.15 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.15 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.128, None),  # 1: stop
    (1.31554, 0.618, (1.544, 55.9)),
    (-4.9895, 0.074, None),
    (-2.19286, 0.24, (1.634, 23.8)),
    (-28.9687, 0.275, None),  # 5
    (-38.6513, 0.24, (1.544, 55.9)),
    (9.5116, 0.175, None),
    (-2.47902, 0.606, (1.544, 55.9)),
    (-0.71469, 0.232, None),
    (-5.7858, 0.336, (1.535, 56.3)),  # 10
    (0.96463, 0.6, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.271, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-6.72116, 3.68309e-01, -6.68373e-01, 1.50809e+00, -2.30038e+00, 2.99135e-01, 1.89622e-01, 0.0),
    3: (-10.2735, -1.26731e-01, -4.50779e-01, 1.08002e-01, 1.93782e-01, -2.4912e+00, 1.41639e+00, 0.0),
    4: (-0.0951866, 3.51701e-02, -2.76237e-01, 7.93218e-01, -3.7093e+00, 5.14231e+00, -4.51671e+00, 0.0),
    5: (-30.0, 8.05284e-02, -1.62356e-01, 1.8435e+00, -3.82014e+00, 2.9154e+00, -1.14527e+00, 0.0),
    6: (-30.0, -7.23433e-01, 8.59405e-01, -4.31607e+00, 1.19221e+01, -9.84355e+00, 0.0, 0.0),
    7: (-0.00000000000000819502, -5.18593e-01, 8.39201e-01, -3.35219e+00, 8.02243e+00, -9.8349e+00, 6.65004e+00, -2.04648e+00),
    8: (-29.9831, -2.41614e-01, 5.27011e-01, -1.2269e+00, 1.38975e+00, -5.25859e-01, -1.28118e-01, 0.0),
    9: (-3.51335, -3.68127e-01, 5.09791e-01, -5.45468e-01, 4.19705e-01, -1.26271e-01, 0.0, 0.0),
    10: (0.0, -2.93435e-01, 1.54769e-01, -1.2588e-02, -3.2995e-02, 2.43339e-02, -5.22732e-03, 0.0),
    11: (-8.42989, -2.28421e-01, 1.56598e-01, -8.50562e-02, 2.99631e-02, -6.35918e-03, 6.0526e-04, 0.0),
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
