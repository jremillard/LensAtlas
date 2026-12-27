"""US9170400B2/embodiment-6: miniature camera lens, 6 elements, 4.8 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.8 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.674, 0.591, (1.535, 55.7)),  # 1
    (14.02, 0.08, None),
    (0.0, 0.329, None),  # 3: stop
    (4.375, 0.328, (1.634, 23.8)),
    (2.411, 0.372, None),  # 5
    (10.687, 0.788, (1.544, 55.9)),
    (-6.229, 0.372, None),
    (-4.569, 0.32, (1.634, 23.8)),
    (-9.573, 0.256, None),
    (-33.901, 0.944, (1.535, 55.7)),  # 10
    (-1.178, 0.265, None),
    (15.372, 0.45, (1.535, 55.7)),
    (1.022, 0.85, None),
    (0.0, 0.37, (1.517, 64.2)),
    (0.0, 0.389, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.2784, -2.5777e-03, 8.6083e-04, 3.2637e-05, 1.6925e-04, -4.916e-05, 5.6877e-05),
    2: (-1.0, -5.8364e-04, 5.0355e-03, 3.8807e-04, -1.0539e-03, -2.8395e-04, 5.5212e-04),
    4: (-17.065, -4.7516e-02, 9.1374e-03, -4.7377e-03, 1.6105e-04, -4.2104e-04, 2.9261e-05),
    5: (-6.4485, -1.4126e-02, 3.0979e-03, 7.2777e-04, -1.2471e-03, 1.3519e-04, 4.6026e-05),
    6: (0.64885, -1.0317e-02, -2.7564e-04, -2.7455e-04, -4.827e-04, 4.2549e-05, 2.0739e-05),
    7: (-0.032553, -1.8045e-02, -1.6399e-03, -1.7291e-03, 4.0073e-04, -5.3762e-05, 0.0),
    8: (3.4416, -1.1775e-02, 2.0135e-03, 4.0579e-04, 6.3492e-04, -6.0716e-05, -1.1102e-05),
    9: (10.458, -2.2692e-02, 2.4939e-03, 3.3609e-04, 6.5754e-05, 8.2448e-06, 0.0),
    10: (-20.0, -1.2217e-02, 9.4706e-04, -2.6752e-04, -9.6236e-05, 2.0539e-05, -3.6476e-06),
    11: (-4.5285, -2.0245e-02, 7.3349e-03, -1.3811e-03, 2.0155e-04, -1.5946e-06, -2.2397e-06),
    12: (-1.0, -3.7173e-02, 7.6159e-04, 6.7092e-04, -3.7364e-05, -3.6085e-06, 2.6455e-07),
    13: (-4.9486, -2.3565e-02, 3.3508e-03, -3.4363e-04, 1.5671e-05, -3.5459e-07, 8.3415e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
