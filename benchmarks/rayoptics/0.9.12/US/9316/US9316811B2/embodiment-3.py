"""US9316811B2/embodiment-3: miniature camera lens, 6 elements, 4.83 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.83 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.339, None),  # 1: stop
    (1.785, 0.791, (1.542, 62.9)),
    (0.0, 0.051, None),
    (-4.817, 0.25, (1.614, 25.6)),
    (-89.145, 0.293, None),  # 5
    (5.908, 0.342, (1.544, 55.9)),
    (6.79, 0.38, None),
    (-8.449, 0.34, (1.634, 23.8)),
    (-4.898, 0.228, None),
    (-19.291, 0.741, (1.583, 30.2)),  # 10
    (4.823, 0.193, None),
    (2.59, 0.963, (1.535, 55.7)),
    (2.152, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.531, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.032213, -3.7484e-03, -1.2366e-02, 3.498e-02, -6.5342e-02, 5.1076e-02, -1.8011e-02, 6.3836e-05),
    3: (-90.0, -8.278e-02, 1.3448e-01, -1.9148e-01, 2.0254e-01, -1.4376e-01, 3.915e-02, -2.4284e-05),
    4: (-87.442, -1.2063e-01, 3.5562e-01, -5.326e-01, 5.3827e-01, -3.0973e-01, 7.3045e-02, -4.8693e-05),
    5: (-1.0, 2.9102e-02, 5.1022e-02, 2.3829e-02, -1.5043e-01, 1.8139e-01, -6.4338e-02, 4.2676e-06),
    6: (-64.905, -5.6106e-02, -6.3646e-02, 1.7648e-01, -2.7542e-01, 2.2466e-01, -6.1189e-02, 1.0878e-05),
    7: (0.38823, -5.5316e-02, -5.7367e-02, 1.7934e-01, -3.4955e-01, 3.7429e-01, -2.0194e-01, 4.6556e-02),
    8: (-0.68399, 1.3533e-03, 4.3848e-02, -1.0208e-01, 5.8869e-02, -1.4059e-02, -4.1136e-04, 2.2488e-11),
    9: (4.0834, 3.207e-02, -2.2431e-02, -1.8953e-02, 1.154e-02, -1.5302e-03, 5.2927e-06, 1.4692e-06),
    10: (-32.76, 4.2013e-02, -1.1475e-01, 7.5519e-02, -4.5883e-02, 1.559e-02, -2.1431e-03, 9.8086e-05),
    11: (-37.7, -1.4141e-03, -6.4857e-03, 1.1997e-04, 3.5938e-04, -5.296e-05, 1.4337e-06, 6.1775e-08),
    12: (-2.5217, -1.4107e-01, 6.3037e-02, -1.8397e-02, 3.4199e-03, -3.8001e-04, 2.2951e-05, -5.8161e-07),
    13: (-1.1626, -1.0722e-01, 3.5611e-02, -9.6073e-03, 1.7203e-03, -1.8819e-04, 1.1208e-05, -2.7566e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
