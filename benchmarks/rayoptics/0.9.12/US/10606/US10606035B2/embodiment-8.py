"""US10606035B2/embodiment-8: miniature camera lens, 7 elements, 5.32 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.32 / 1.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.542, None),  # 1: stop
    (2.708, 0.573, (1.545, 56.1)),
    (5.895, 0.077, None),
    (3.244, 0.3, (1.65, 21.5)),
    (2.019, 0.08, None),  # 5
    (3.062, 0.764, (1.544, 56)),
    (43.137, 0.438, None),
    (-31.569, 0.353, (1.639, 23.5)),
    (-100.0, 0.301, None),
    (-5.23, 0.819, (1.544, 56)),  # 10
    (-5.236, 0.05, None),
    (2.028, 0.521, (1.534, 55.9)),
    (2.918, 1.044, None),
    (5.843, 0.427, (1.534, 55.9)),
    (1.953, 0.5, None),  # 15
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.356, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.49818, 4.7203e-03, -5.3729e-04, -8.759e-04, 6.7349e-05, 1.2547e-04, -4.4185e-05, 0.0, 0.0, 0.0),
    3: (-20.768, 5.3473e-02, -6.8352e-02, 4.512e-02, -1.7186e-02, 3.5777e-03, -3.334e-04, 0.0, 0.0, 0.0),
    4: (-25.344, 8.9287e-02, -1.4462e-01, 1.0661e-01, -4.4467e-02, 9.9435e-03, -9.3018e-04, 0.0, 0.0, 0.0),
    5: (-2.5045, -1.1999e-03, -4.0489e-02, 1.7591e-02, 4.9188e-04, -1.6417e-03, 2.2665e-04, 0.0, 0.0, 0.0),
    6: (1.8024, -1.2801e-02, 4.201e-03, -3.2793e-02, 2.9161e-02, -9.4901e-03, 1.1106e-03, 0.0, 0.0, 0.0),
    7: (-8.6102, -1.7803e-02, 1.6589e-03, 1.8893e-03, 3.9254e-04, -2.8986e-04, 1.4827e-04, 0.0, 0.0, 0.0),
    8: (90.0, -6.0269e-02, -1.5721e-02, 6.1518e-03, 4.48e-03, -2.587e-03, 5.9455e-04, -7.3364e-05, 0.0, 0.0),
    9: (-20.0, -2.3402e-02, -2.6129e-02, 8.1134e-03, 4.3615e-03, -2.5727e-03, 5.1744e-04, -2.745e-05, 0.0, 0.0),
    10: (-86.431, -1.2625e-02, 3.3613e-02, -7.595e-02, 7.9621e-02, -5.6998e-02, 2.8098e-02, -8.9132e-03, 1.6058e-03, -1.2272e-04),
    11: (-90.0, -1.2551e-01, 1.056e-01, -8.8913e-02, 5.756e-02, -2.7448e-02, 8.9776e-03, -1.8692e-03, 2.1902e-04, -1.0729e-05),
    12: (-0.85023, -5.6841e-02, 1.348e-02, -1.4428e-02, 7.5632e-03, -2.6655e-03, 7.104e-04, -1.4304e-04, 1.7795e-05, -9.3503e-07),
    13: (-0.39054, 3.5271e-02, -4.2435e-02, 1.3837e-02, -2.2591e-03, 8.2393e-05, 3.8541e-05, -7.4045e-06, 5.3504e-07, -1.373e-08),
    14: (0.79729, -1.4707e-01, 5.3927e-02, -1.4235e-02, 2.1354e-03, 7.0196e-05, -8.1365e-05, 1.2385e-05, -8.0796e-07, 2.0017e-08),
    15: (-5.4844, -9.0133e-02, 4.0519e-02, -1.4448e-02, 3.622e-03, -6.2213e-04, 7.095e-05, -5.0613e-06, 2.0257e-07, -3.4591e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
