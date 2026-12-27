"""US10073247B2/table-21: wide-angle lens, 5 elements, 1.88 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.88 / 1.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-664.758, 1.0, (1.626, 21.5)),  # 1
    (3.249, 0.764, None),
    (-5.923, 0.8, (1.616, 23.5)),
    (6.105, 1.266, None),
    (11.129, 1.362, (1.616, 23.5)),  # 5
    (-3.5, -0.122, None),
    (0.0, 0.222, None),  # 7: stop
    (1.911, 1.514, (1.505, 56.8)),
    (193.947, 1.394, None),
    (-3.551, 0.8, (1.616, 23.5)),  # 10
    (-5.5, 0.5, None),
    (0.0, 0.4, (1.508, 64.2)),
    (0.0, 0.096, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, -1.3451e-02, 5.1078e-03, -7.5513e-04, 5.3419e-05, -1.4898e-06, 4.9051e-21, 7.0342e-23),
    2: (3.1321, -2.5969e-02, 1.7369e-02, -6.8633e-03, 4.0129e-03, -5.5834e-04, 4.9017e-21, 7.0312e-23),
    3: (-1.0, 3.9068e-02, -8.4614e-03, 3.0231e-03, -1.2891e-03, 3.8019e-19, 0.0, 0.0),
    4: (18.176, 6.415e-02, -1.0235e-02, -6.753e-03, -1.6801e-03, 3.7999e-19, 0.0, 0.0),
    5: (-1.0, 8.5395e-03, -1.0337e-02, 2.7429e-03, -2.9965e-03, 7.7758e-20, 0.0, 0.0),
    6: (0.8746, -6.3512e-03, -2.9836e-03, -1.2667e-03, -8.7844e-05, 7.8658e-20, 4.904e-21, 7.0313e-23),
    8: (-0.10278, 9.8389e-04, 5.6487e-04, 4.0982e-04, -6.2285e-05, 7.8321e-20, 4.9011e-21, 7.0312e-23),
    9: (-1.0, 5.4986e-02, 1.7533e-02, -3.5802e-03, 4.0619e-03, 7.8065e-20, 0.0, 0.0),
    10: (0.37054, -4.6831e-02, 1.2161e-03, -7.0745e-03, 1.4577e-03, 7.9167e-10, 0.0, 0.0),
    11: (-1.0, -8.072e-02, 1.4443e-02, -2.6778e-03, 9.8629e-05, 6.3261e-09, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10}  # number: front surface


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
