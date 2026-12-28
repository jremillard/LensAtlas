"""US8908288B2/embodiment-13: miniature camera lens, 5 elements, 3.36 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.36 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.025, None),  # 1: stop
    (2.962, 0.548, (1.544, 55.9)),
    (29.705, 0.168, None),
    (7.63, 0.532, (1.544, 55.9)),
    (-4.499, 0.186, None),  # 5
    (-1.931, 0.3, (1.633, 23.4)),
    (-16.205, 0.21, None),
    (-11.76, 1.012, (1.544, 55.9)),
    (-0.841, 0.07, None),
    (3.041, 0.506, (1.53, 55.8)),  # 10
    (0.7, 0.85, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.419, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.4544, -2.8978e-02, -1.6427e-02, -7.6389e-02, 4.6871e-02, -8.7563e-02, 0.0),
    3: (-15.0, -1.562e-01, -1.5905e-01, 1.011e-01, -1.314e-01, 3.3716e-02, 0.0),
    4: (-15.0, -1.4527e-01, -1.6398e-01, -5.0097e-02, -7.8923e-02, 6.1352e-03, 0.0),
    5: (-15.0, -5.0441e-02, -1.778e-01, 3.1809e-03, 1.8381e-02, -8.4816e-03, 0.0),
    6: (-4.1176, -1.0231e-01, -4.0379e-02, -1.1049e-02, 5.5871e-02, -1.7437e-02, 0.0),
    7: (4.0204, -6.3289e-02, 4.7638e-03, 8.0429e-03, 3.0615e-03, -2.4581e-03, 0.0),
    8: (15.0, -2.9332e-02, -3.2304e-02, -4.0498e-02, 2.4665e-02, -3.0539e-04, 0.0),
    9: (-3.6062, -9.319e-02, 4.1e-03, -1.3812e-03, -2.6976e-03, -1.8323e-04, 1.0395e-03),
    10: (-15.0, -7.6472e-02, -4.8767e-02, 3.361e-02, -3.0136e-03, -1.9449e-03, 3.3436e-04),
    11: (-3.8893, -7.8371e-02, 2.0182e-02, -3.4054e-03, 4.0522e-04, -5.0325e-05, 3.5989e-06),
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
