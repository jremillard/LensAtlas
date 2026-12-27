"""US10996444B2/embodiment-6: miniature camera lens, 9 elements, 1.03 mm, f/1.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.03 / 1.78

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.005, 0.9, (1.589, 61.3)),  # 1
    (2.846, 1.881, None),
    (-20.606, 0.7, (1.544, 55.9)),
    (1.384, 1.074, None),
    (-4.258, 0.65, (1.582, 30.2)),  # 5
    (20.964, 0.025, (1.485, 53.2)),
    (-66.812, 0.812, (1.669, 19.5)),
    (-1.937, 0.05, None),
    (4.564, 0.6, (1.544, 55.9)),
    (-3.483, -0.049, None),  # 10
    (0.0, 0.15, None),  # 11: stop
    (36.318, 0.6, (1.639, 23.5)),
    (0.618, 0.01, (1.55, 43.9)),
    (0.554, 2.186, (1.534, 55.9)),
    (-1.887, 0.8, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.2, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.396, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-87.496, 4.1316e-03, -9.8884e-04, 1.771e-03, -6.4669e-04, 1.0138e-04, 0.0),
    4: (0.036801, -6.471e-02, 1.5653e-03, -7.8353e-04, 3.8697e-03, -1.0039e-22, 0.0),
    5: (-27.51, -1.9105e-01, 2.9897e-02, 0.0, 0.0, 0.0, 0.0),
    6: (67.324, -2.8043e-01, 8.51e-02, -1.3526e-02, 1.7331e-02, -1.0039e-22, 0.0),
    7: (-79.706, -9.7472e-02, -4.0835e-03, 4.5362e-02, -2.4022e-02, -1.0039e-22, -5.912e-06),
    8: (-1.7479, 8.6658e-03, -7.3984e-03, 0.0, 0.0, 0.0, 0.0),
    9: (14.988, 7.6739e-02, 6.4635e-04, 0.0, 0.0, 0.0, 0.0),
    10: (-3.6771, 2.4241e-02, 3.7251e-03, 0.0, 0.0, 0.0, 0.0),
    12: (66.624, -7.4939e-02, 2.8045e-02, -4.5272e-02, -2.1442e-03, -6.7516e-18, 0.0),
    13: (-0.75304, -4.4412e-01, 2.6518e-01, -2.4945e-01, 1.5972e-01, -6.3164e-02, 0.0),
    14: (-1.0329, -7.1905e-01, 1.3838e+00, -1.7165e+00, 1.2108e+00, -3.4067e-01, 0.0),
    15: (-8.9705, -1.1487e-01, 1.0714e-01, -6.9071e-02, 2.6133e-02, -4.4781e-03, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 5: 7, 6: 9, 7: 12, 9: 14}  # number: front surface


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
