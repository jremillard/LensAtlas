"""US9435983B2/embodiment-4: miniature camera lens, 6 elements, 4.1 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.1 / 1.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.817, 0.802, (1.544, 55.9)),  # 1
    (29.842, 0.035, None),
    (0.0, 0.027, None),  # 3: stop
    (3.072, 0.304, (1.639, 23.5)),
    (1.662, 0.288, None),  # 5
    (6.373, 0.658, (1.544, 55.9)),
    (41.578, 0.07, None),
    (15.564, 0.461, (1.639, 23.5)),
    (7.716, 0.273, None),
    (2.385, 0.504, (1.544, 55.9)),  # 10
    (4.04, 0.321, None),
    (3.639, 0.534, (1.544, 55.9)),
    (1.622, 0.35, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.189, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.020413, 1.98e-03, -2.1824e-02, 5.5066e-02, -6.8455e-02, 3.9819e-02, -9.2346e-03, 0.0),
    2: (8.5838, -1.5474e-01, 3.7877e-01, -4.9756e-01, 3.7956e-01, -1.5791e-01, 2.6861e-02, 0.0),
    4: (-40.271, -1.6443e-01, 3.9385e-01, -5.1203e-01, 3.9244e-01, -1.5769e-01, 2.4416e-02, 0.0),
    5: (-12.872, 1.1666e-01, -2.3851e-01, 4.7733e-01, -5.5333e-01, 3.4824e-01, -8.5574e-02, 0.0),
    6: (-37.622, -1.3413e-02, -2.2469e-02, 2.6695e-02, -4.7173e-02, 3.104e-02, -2.5096e-04, 0.0),
    7: (-90.0, -7.4026e-02, 6.7851e-02, -1.0023e-01, -1.0844e-01, 3.021e-01, -2.1076e-01, 4.8768e-02),
    8: (-90.0, -1.3987e-01, 2.3682e-01, -4.3391e-01, 4.0368e-01, -1.669e-01, 2.0973e-02, 0.0),
    9: (-6.3342, -2.0514e-01, 2.6373e-01, -2.9979e-01, 2.1865e-01, -8.0623e-02, 1.1469e-02, 0.0),
    10: (-18.395, -3.6915e-02, 3.1147e-02, -8.2651e-02, 5.1503e-02, -1.7897e-02, 2.7803e-03, 0.0),
    11: (-86.485, -1.3136e-02, 1.3736e-02, -2.6701e-02, 1.111e-02, -1.7318e-03, 8.6846e-05, 0.0),
    12: (-0.56459, -3.6519e-01, 1.9177e-01, -5.8936e-02, 1.3467e-02, -2.2598e-03, 2.3247e-04, -1.0458e-05),
    13: (-1.0924, -2.9045e-01, 1.664e-01, -7.4927e-02, 2.2649e-02, -4.1739e-03, 4.174e-04, -1.7201e-05),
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
