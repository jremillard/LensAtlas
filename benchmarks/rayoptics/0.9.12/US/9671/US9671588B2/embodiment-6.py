"""US9671588B2/embodiment-6: miniature camera lens, 6 elements, 4.03 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.03 / 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.7, 0.335, (1.544, 55.9)),  # 1
    (1.865, 0.303, None),
    (0.0, -0.047, None),  # 3: stop
    (1.901, 0.534, (1.544, 55.9)),
    (-8.295, 0.05, None),  # 5
    (102.239, 0.265, (1.639, 23.5)),
    (2.492, 0.403, None),
    (4.782, 0.333, (1.639, 23.5)),
    (6.004, 0.314, None),
    (-3.233, 0.678, (1.544, 55.9)),  # 10
    (-0.866, 0.05, None),
    (-8.125, 0.611, (1.544, 55.9)),
    (1.199, 0.75, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.311, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.32057, -2.6126e-02, -6.0019e-03, -1.2882e-02, 6.7825e-03, -3.932e-03, 0.0),
    2: (-0.58285, -5.5272e-02, -3.1834e-02, 3.179e-03, 0.0, 0.0, 0.0),
    4: (-4.5187, 4.9583e-02, -4.9241e-02, -1.8385e-02, 1.646e-02, 0.0, 0.0),
    5: (-90.0, 9.0479e-02, -3.0985e-01, 3.301e-01, -1.3335e-01, 0.0, 0.0),
    6: (-90.0, 9.217e-02, -3.0386e-01, 3.9526e-01, -1.7932e-01, 5.2719e-03, 0.0),
    7: (2.9881, -2.3305e-02, -4.1487e-02, 6.9733e-02, -4.0368e-02, -1.1145e-03, 0.0),
    8: (11.94, -7.143e-02, -8.5848e-03, -1.5609e-02, -3.1221e-03, 4.7077e-04, 0.0),
    9: (-20.465, -5.6625e-02, 3.2675e-02, -5.625e-02, 3.9067e-02, -1.734e-02, 3.545e-03),
    10: (-1.6368, -1.077e-01, -1.3003e-02, 1.7688e-01, -1.3908e-01, 4.3536e-02, -5.1505e-03),
    11: (-2.5106, 2.4797e-02, -1.9988e-01, 2.7655e-01, -1.423e-01, 3.2856e-02, -2.8977e-03),
    12: (9.2904, -1.4956e-02, 3.9582e-02, -2.2307e-02, 5.6135e-03, -6.5853e-04, 3.0064e-05),
    13: (-8.8205, -5.4797e-02, 2.276e-02, -7.0516e-03, 1.2827e-03, -1.4239e-04, 7.2813e-06),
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
