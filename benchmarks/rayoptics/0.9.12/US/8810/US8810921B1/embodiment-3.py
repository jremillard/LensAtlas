"""US8810921B1/embodiment-3: miniature camera lens, 5 elements, 3.45 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.45 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.186, None),  # 1: stop
    (1.724, 0.378, (1.544, 55.9)),
    (1.743, 0.092, None),
    (1.515, 0.377, (1.544, 55.9)),
    (4.675, 0.349, None),  # 5
    (-4.473, 0.405, (1.65, 21.4)),
    (27.97, 0.156, None),
    (-5.362, 0.747, (1.535, 55.7)),
    (-0.994, 0.363, None),
    (2.4, 0.332, (1.535, 55.7)),  # 10
    (0.855, 0.8, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.402, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-9.3744, 1.6007e-01, 4.076e-04, -7.4151e-01, 2.2773e+00, -3.5597e+00, 2.8616e+00, -9.828e-01),
    3: (-7.1658, -7.6615e-02, -1.6688e-01, 5.3163e-01, -1.314e+00, 1.3554e+00, -6.0013e-01, 4.8644e-02),
    4: (-3.5348, -1.0353e-01, -1.3223e-01, 3.5962e-01, -1.279e+00, 1.3966e+00, -6.5443e-01, 1.7377e-01),
    5: (-13.963, -7.4883e-02, -1.3289e-01, 5.8826e-02, -5.6454e-01, 9.4579e-01, -5.0657e-01, 1.0009e-01),
    6: (5.0, -2.2792e-01, -1.7151e-01, 4.6872e-01, -1.026e+00, 1.8931e+00, -1.518e+00, 4.3319e-01),
    7: (-30.0, -1.2805e-01, 2.04e-01, -7.5453e-01, 1.1443e+00, -7.509e-01, 2.1057e-01, -1.4115e-02),
    8: (0.72026, 6.182e-02, 4.0378e-01, -1.2873e+00, 1.6451e+00, -1.0807e+00, 3.5886e-01, -4.7639e-02),
    9: (-3.5375, -7.4368e-02, 1.5592e-01, -1.0484e-01, 1.5269e-02, 2.8393e-02, -1.7116e-02, 2.8492e-03),
    10: (-0.29236, -2.1542e-01, 8.0204e-02, -2.7439e-02, 7.9186e-03, -1.6123e-03, 2.1098e-04, -1.4392e-05),
    11: (-3.8262, -1.3262e-01, 6.373e-02, -2.4279e-02, 6.0373e-03, -9.6057e-04, 8.8184e-05, -3.5305e-06),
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
