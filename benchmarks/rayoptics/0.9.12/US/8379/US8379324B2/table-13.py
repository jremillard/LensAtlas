"""US8379324B2/table-13: miniature camera lens, 5 elements, 4.5 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.5 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.59669, 0.748, (1.544, 55.9)),  # 1
    (-11.3044, 0.04, None),
    (0.0, 0.067, None),  # 3: stop
    (-15.7509, 0.26, (1.634, 23.8)),
    (2.70683, 0.398, None),  # 5
    (-19.5312, 0.303, (1.634, 23.8)),
    (-10.2953, 0.565, None),
    (-4.7079, 0.765, (1.544, 55.9)),
    (-1.24737, 0.61, None),
    (-1.16694, 0.32, (1.544, 55.9)),  # 10
    (-13.6054, 0.6, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.182, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.638905, 1.98831e-02, 2.26866e-02, -3.85164e-02, 5.41141e-02, -3.53269e-02, 8.81495e-03, 0.0),
    2: (-1.0, 5.58766e-02, -3.30644e-02, 2.85439e-02, -4.06475e-02, 3.86308e-02, -1.39844e-02, 0.0),
    4: (3.0, 4.97593e-02, -4.89253e-03, -2.45694e-02, 9.64193e-02, -1.39896e-01, 8.44376e-02, 0.0),
    5: (-1.0, 1.37048e-03, 3.50307e-02, 7.96323e-03, -4.57772e-02, 5.34506e-02, -5.02024e-04, 0.0),
    6: (-40.0, -1.96079e-01, 2.20981e-02, -1.39082e-01, 5.22288e-02, 2.56772e-02, 2.50159e-04, 0.0),
    7: (-1.0, -1.49086e-01, 4.29332e-02, -8.21071e-02, 6.42961e-02, -2.17038e-02, 1.56627e-02, 0.0),
    8: (-8.21067, -9.43368e-02, 4.63557e-02, 1.25029e-02, -1.7087e-02, 6.63112e-03, -1.29311e-03, 0.0),
    9: (-0.74187, 3.53659e-02, -1.01167e-02, 3.31653e-02, -1.21002e-02, 1.04455e-03, 2.28381e-05, 0.0),
    10: (-1.64207, 1.1477e-01, -4.22375e-02, 7.53931e-03, -6.77923e-04, 5.42692e-05, -3.44482e-06, 7.42044e-09),
    11: (-1.0, 2.54914e-02, -1.51341e-02, 1.9934e-03, 1.58247e-05, -2.62516e-05, -2.31161e-06, 7.01646e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
