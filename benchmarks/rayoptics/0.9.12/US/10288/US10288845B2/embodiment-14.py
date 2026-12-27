"""US10288845B2/embodiment-14: camera lens, 5 elements, 11.51 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 11.51 / 2.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.11, None),  # 1: stop
    (2.804, 2.246, (1.545, 56)),
    (13.497, 0.052, None),
    (53.703, 0.325, (1.671, 19.3)),
    (4.736, 1.146, None),  # 5
    (-7.161, 0.289, (1.66, 20.4)),
    (-40.226, 0.247, None),
    (3.571, 0.841, (1.671, 19.3)),
    (27.845, 0.648, None),
    (-7.064, 0.419, (1.65, 21.5)),  # 10
    (59.771, 0.5, None),
    (0.0, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 3.373, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.10799, -5.7613e-04, 5.0481e-04, -8.8827e-05, 1.5921e-05, -1.5293e-06, 0.0, 0.0),
    3: (20.252, 1.1991e-04, 4.7394e-03, -1.978e-03, 2.0858e-04, 3.5783e-06, 0.0, 0.0),
    4: (-80.34, 4.1935e-02, -3.4361e-02, 1.5574e-02, -3.2841e-03, 2.7237e-04, 0.0, 0.0),
    5: (-41.945, 1.1295e-01, -8.6655e-02, 4.2502e-02, -1.0039e-02, 1.2014e-03, 0.0, 0.0),
    6: (12.247, 1.7225e-01, -2.3059e-01, 1.5004e-01, -5.0878e-02, 8.5971e-03, -5.7152e-04, 0.0),
    7: (99.0, 1.9043e-01, -3.0358e-01, 2.214e-01, -8.4951e-02, 1.6303e-02, -1.2505e-03, 0.0),
    8: (2.1313, 1.7786e-02, -7.6797e-02, 7.1756e-02, -3.0517e-02, 6.5808e-03, -5.9644e-04, 0.0),
    9: (99.0, -4.4982e-02, 3.1568e-02, -1.9789e-02, 1.5993e-02, -6.9533e-03, 1.6955e-03, -1.7419e-04),
    10: (10.486, -9.4701e-02, 4.4275e-02, -7.2973e-03, -3.5145e-03, 3.6712e-03, -1.3052e-03, 1.7957e-04),
    11: (-99.0, -6.8194e-02, 5.5374e-02, -3.8734e-02, 2.1228e-02, -7.3834e-03, 1.3909e-03, -1.0774e-04),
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
