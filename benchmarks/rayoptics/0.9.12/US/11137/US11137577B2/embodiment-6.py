"""US11137577B2/embodiment-6: miniature camera lens, 6 elements, 5.59 mm, f/2.49. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.59 / 2.49

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.505, None),  # 1: stop
    (1.521, 0.778, (1.545, 56.1)),
    (-19.396, 0.161, None),
    (-7.114, 0.15, (1.614, 26)),
    (3.625, 0.366, None),  # 5
    (0.0, 0.267, None),
    (143.043, 0.2, (1.688, 18.7)),
    (-97.498, 1.186, None),
    (3.095, 0.468, (1.544, 56)),
    (1.762, 0.25, None),  # 10
    (99.818, 0.355, (1.66, 20.4)),
    (-200.0, 0.036, None),
    (16.656, 0.44, (1.688, 18.7)),
    (10.673, 0.602, None),
    (0.0, 0.08, (1.517, 64.2)),  # 15
    (0.0, 0.051, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.27454, 1.3479e-02, -2.9834e-03, 1.8617e-02, -1.4957e-02, 7.2875e-03, 0.0, 0.0, 0.0),
    3: (-99.0, 1.3971e-02, 4.1519e-02, -5.6148e-02, 4.7997e-02, -1.7961e-02, 0.0, 0.0, 0.0),
    4: (-67.376, 1.2816e-02, 1.5439e-01, -2.2026e-01, 1.6673e-01, -6.2611e-02, 0.0, 0.0, 0.0),
    5: (-32.452, 1.0798e-01, 1.1962e-01, -2.2891e-01, 3.799e-01, -3.0876e-01, 1.1213e-01, 0.0, 0.0),
    7: (90.0, -1.7682e-01, 1.6418e-01, -2.7067e-02, 1.1955e-01, -1.2271e-01, 2.9243e-02, 0.0, 0.0),
    8: (-99.0, -1.5516e-01, 1.7799e-01, -6.7291e-02, 1.1003e-01, -5.6528e-02, 0.0, 0.0, 0.0),
    9: (-0.74334, -1.932e-01, 3.1852e-02, -4.0416e-02, 5.0567e-02, -2.5815e-02, 6.1233e-03, -5.5546e-04, 0.0),
    10: (-8.6006, -6.4659e-02, -7.0773e-02, 9.5263e-02, -5.4295e-02, 1.6696e-02, -2.7565e-03, 2.0951e-04, -4.0565e-06),
    11: (6.5014, -8.7915e-02, 7.7161e-02, -1.8723e-02, -7.5584e-03, 5.4222e-03, -1.2791e-03, 1.3923e-04, -5.9078e-06),
    12: (-99.0, 5.7742e-02, -3.1135e-02, 8.0142e-03, -2.9567e-03, 8.5514e-04, -1.1777e-04, 5.9826e-06, 0.0),
    13: (35.795, 3.4839e-02, -1.058e-02, 1.1545e-03, 3.1217e-06, -8.1698e-06, 1.7811e-07, 0.0, 0.0),
    14: (0.90876, -1.1261e-01, 7.7734e-02, -2.2879e-02, 3.537e-03, -2.8295e-04, 9.1909e-06, 0.0, 0.0),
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
