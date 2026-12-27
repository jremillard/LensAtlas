"""US10795123B2/embodiment-7: wide-angle lens, 6 elements, 0.9 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.9 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (42.058, 1.314, (1.697, 55.5)),  # 1
    (5.014, 1.697, None),
    (122.533, 2.3, (1.544, 55.9)),
    (2.675, 2.903, None),
    (-30.093, 3.5, (1.639, 23.5)),  # 5
    (-4.936, 1.417, None),
    (0.0, 0.096, None),  # 7: stop
    (4.009, 3.116, (1.544, 55.9)),
    (-0.638, 0.03, (1.485, 53.2)),
    (-0.632, 0.721, (1.639, 23.5)),  # 10
    (-1.542, 1.006, None),
    (0.0, 0.7, (1.517, 64.2)),
    (0.0, 0.722, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (95.0, 3.0251e-02, -5.1484e-03, 7.5624e-04, -7.4074e-05, 4.5088e-06, -1.5814e-07, 2.3991e-09),
    4: (-0.67187, 2.7259e-02, -2.285e-03, -3.7441e-04, 4.0406e-05, -8.2585e-07, 0.0, 0.0),
    5: (90.572, -2.8772e-03, 4.6693e-04, -3.4262e-05, 4.1041e-06, 0.0, 0.0, 0.0),
    6: (-3.9119, 1.9575e-03, -3.2521e-05, 1.0155e-04, -8.9056e-06, 0.0, 0.0, 0.0),
    8: (-1.4776, 1.2825e-02, -4.3925e-03, 5.1428e-03, -1.9056e-03, 0.0, 0.0, 0.0),
    9: (-0.81925, -1.6137e-01, 5.0348e-01, -2.338e-01, -1.1178e-02, 2.5476e-02, 0.0, 0.0),
    10: (-0.86276, 1.1662e-02, 1.3034e-01, -3.3085e-02, -1.7839e-02, 9.3746e-03, 0.0, 0.0),
    11: (-2.9676, -1.1507e-02, 5.9592e-03, -9.9863e-05, -2.6353e-05, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10}  # number: front surface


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
