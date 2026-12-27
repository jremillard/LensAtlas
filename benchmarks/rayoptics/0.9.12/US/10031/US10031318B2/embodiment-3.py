"""US10031318B2/embodiment-3: miniature camera lens, 6 elements, 4.78 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.78 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.408, None),  # 1: stop
    (1.732, 0.667, (1.544, 55.9)),
    (8.455, 0.078, None),
    (11.13, 0.26, (1.66, 20.4)),
    (3.98, 0.287, None),  # 5
    (0.0, 0.007, None),
    (9.873, 0.49, (1.544, 55.9)),
    (11.498, 0.378, None),
    (5.846, 0.341, (1.639, 23.3)),
    (4.719, 0.394, None),  # 10
    (2.475, 0.45, (1.544, 55.9)),
    (4.333, 0.443, None),
    (3.596, 0.533, (1.514, 56.8)),
    (1.564, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),  # 15
    (0.0, 0.302, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.37196, -1.123e-02, -2.7721e-03, -5.7758e-03, -5.5846e-03, 7.9736e-03, -5.8472e-03, 0.0),
    3: (-42.095, -6.1071e-02, 4.5866e-02, 9.393e-03, -5.7417e-02, 3.6916e-02, -8.7035e-03, 0.0),
    4: (26.816, -9.5251e-02, 1.2687e-01, -2.3226e-02, -7.2231e-02, 7.0612e-02, -1.8872e-02, 0.0),
    5: (-88.743, 1.149e-01, -2.1947e-01, 4.8615e-01, -5.6789e-01, 3.5338e-01, -8.04e-02, 0.0),
    7: (-20.842, -6.3291e-02, -1.3178e-02, 4.6269e-02, -7.3835e-02, 5.1714e-02, -3.5375e-03, 0.0),
    8: (17.641, -6.824e-02, 3.617e-02, -4.4271e-02, -1.6435e-02, 7.7254e-02, -5.9515e-02, 1.6908e-02),
    9: (4.4077, -1.2257e-01, 6.9073e-02, -2.8139e-02, -2.3998e-02, 1.8326e-02, -3.5977e-03, 0.0),
    10: (-21.202, -1.3223e-01, 6.7145e-02, 5.9169e-03, -4.3672e-02, 2.7089e-02, -6.631e-03, 5.7174e-04),
    11: (-15.011, 4.0025e-02, -1.2177e-01, 8.7533e-02, -3.7035e-02, 7.3166e-03, -4.6464e-04, -1.009e-05),
    12: (-62.436, 3.9468e-02, -9.2988e-02, 6.3506e-02, -2.5966e-02, 6.058e-03, -7.3735e-04, 3.6334e-05),
    13: (-1.5476, -3.0161e-01, 1.3678e-01, -3.4348e-02, 5.4802e-03, -5.541e-04, 3.2515e-05, -8.4498e-07),
    14: (-6.6614, -1.3571e-01, 5.7839e-02, -1.5853e-02, 2.7663e-03, -2.9995e-04, 1.8426e-05, -4.8553e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
