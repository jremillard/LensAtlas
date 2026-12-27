"""US10670837B2/embodiment-3: wide-angle lens, 7 elements, 3.41 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.41 / 1.42

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.823, 0.221, (1.582, 30.2)),  # 1
    (-1.84, 0.323, None),
    (0.0, -0.302, None),  # 3: stop
    (2.354, 0.397, (1.544, 56)),
    (2.146, 0.144, None),  # 5
    (2.339, 0.537, (1.544, 56)),
    (-7.738, 0.02, None),
    (2.277, 0.2, (1.669, 19.5)),
    (1.586, 0.489, None),
    (-34.032, 0.588, (1.544, 56)),  # 10
    (-11.67, 0.337, None),
    (5.072, 0.571, (1.544, 56)),
    (-16.39, 0.494, None),
    (3.227, 0.672, (1.582, 30.2)),
    (1.383, 0.4, None),  # 15
    (0.0, 0.1, (1.517, 64.2)),
    (0.0, 0.105, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-4.1012, -2.2966e-02, 2.0502e-02, -6.8551e-03, 8.6722e-04, 2.4318e-05, -1.0443e-05, 0.0),
    2: (-7.6802, -4.1464e-02, 3.7417e-02, -1.5471e-02, 3.7586e-03, -5.4801e-04, 4.2358e-05, 0.0),
    4: (-1.0687, -2.0323e-02, 4.04e-02, -6.0118e-02, 5.1248e-02, -2.4911e-02, 5.0571e-03, 0.0),
    5: (-4.0056, -1.4495e-01, 1.8111e-01, -2.3728e-01, 1.7371e-01, -6.7407e-02, 1.1254e-02, 0.0),
    6: (-6.4956, -1.2729e-02, 6.0954e-03, -3.7368e-02, 1.2548e-02, 6.0994e-03, -2.8199e-03, 0.0),
    7: (18.82, 3.743e-02, -7.229e-03, -4.0623e-03, 4.7461e-03, -2.9366e-03, 2.629e-04, 0.0),
    8: (-8.2639, -2.9164e-02, 1.4799e-02, -6.7544e-03, 7.9952e-03, -7.6395e-03, 1.9084e-03, 0.0),
    9: (-3.6801, -3.0979e-02, 3.7837e-02, -2.2372e-02, 7.8508e-03, -2.551e-03, 5.6105e-04, 0.0),
    10: (87.649, 9.3608e-03, 1.0807e-03, 1.248e-02, -1.3143e-02, 6.7591e-03, -1.6915e-03, 1.7129e-04),
    11: (34.817, -3.7922e-02, 7.8793e-03, -3.0131e-03, 4.2216e-03, -2.3337e-03, 4.905e-04, 0.0),
    12: (-9.7133, -1.3893e-02, -6.1056e-03, 1.003e-03, -4.9218e-03, 3.3625e-03, -1.0511e-03, 1.22e-04),
    13: (-87.465, -5.0377e-02, 5.0865e-02, -4.8413e-02, 2.3942e-02, -7.4653e-03, 1.3693e-03, -1.0698e-04),
    14: (-77.925, -1.1369e-01, -4.7749e-02, 6.7972e-02, -4.0596e-02, 1.3454e-02, -2.2798e-03, 1.5163e-04),
    15: (-6.217, -5.8482e-02, 1.8221e-02, -4.0404e-03, 4.8183e-04, -2.8528e-05, 6.1492e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
