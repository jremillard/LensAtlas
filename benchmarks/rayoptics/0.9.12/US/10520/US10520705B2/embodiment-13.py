"""US10520705B2/embodiment-13: miniature camera lens, 6 elements, 4.65 mm, f/1.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.65 / 1.77

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.485, None),  # 1: stop
    (1.78, 0.793, (1.543, 56.5)),
    (-626.919, 0.045, None),
    (407.607, 0.245, (1.634, 23.8)),
    (4.026, 0.268, None),  # 5
    (0.0, 0.19, None),
    (104.187, 0.313, (1.584, 28.2)),
    (14.227, 0.21, None),
    (-97.512, 0.257, (1.584, 28.2)),
    (-90.617, 0.457, None),  # 10
    (3.027, 0.751, (1.53, 55.8)),
    (95.969, 0.778, None),
    (-40.705, 0.43, (1.535, 56.3)),
    (2.23, 0.4, None),
    (0.0, 0.11, (1.517, 64.2)),  # 15
    (0.0, 0.196, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.53616, -4.5479e-03, 5.8514e-02, -1.0197e-01, 9.4332e-02, -4.4798e-02, 7.2895e-03, 0.0, 0.0, 0.0),
    3: (0.0, -3.8493e-02, 9.6768e-02, -1.1127e-01, 5.469e-02, -1.0979e-02, 0.0, 0.0, 0.0, 0.0),
    4: (90.0, -2.6273e-02, 1.3728e-01, -1.4614e-01, 7.6703e-02, -1.06e-02, -3.9661e-04, 0.0, 0.0, 0.0),
    5: (2.0476, 7.1477e-04, 1.1124e-01, -1.9886e-01, 2.6361e-01, -1.9006e-01, 6.3215e-02, 0.0, 0.0, 0.0),
    7: (-90.0, -1.0817e-01, 6.527e-02, -1.6441e-01, 1.9073e-01, -1.4248e-01, 4.5006e-02, 0.0, 0.0, 0.0),
    8: (89.563, -1.4455e-01, 1.4549e-01, -2.0559e-01, 1.6669e-01, -8.8401e-02, 2.1743e-02, 0.0, 0.0, 0.0),
    9: (60.0, -1.4904e-01, 6.5288e-02, 8.7633e-02, -1.1786e-01, 5.0708e-02, -7.9864e-03, 0.0, 0.0, 0.0),
    10: (-0.000000000000039284, -1.5812e-01, 6.562e-02, 3.3367e-02, -3.068e-02, 7.0067e-03, -1.7039e-04, -8.6476e-05, 0.0, 0.0),
    11: (-1.8635, -5.099e-02, 4.2908e-03, 9.7441e-03, -8.351e-03, 2.9357e-03, -5.4181e-04, 5.4798e-05, -2.837e-06, 5.7292e-08),
    12: (68.527, 1.0945e-02, -2.3211e-02, 1.9106e-02, -9.6536e-03, 2.9137e-03, -5.4e-04, 6.0053e-05, -3.6577e-06, 9.3626e-08),
    13: (32.653, -1.9132e-01, 9.129e-02, -2.9055e-02, 8.111e-03, -1.7735e-03, 2.5773e-04, -2.2679e-05, 1.0903e-06, -2.1986e-08),
    14: (-4.9519, -1.2328e-01, 5.3645e-02, -1.6209e-02, 3.2863e-03, -4.2946e-04, 3.5421e-05, -1.7968e-06, 5.2325e-08, -6.9584e-10),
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
