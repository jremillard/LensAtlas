"""US10082646B2/embodiment-5: wide-angle lens, 6 elements, 2.87 mm, f/2.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.87 / 2.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.265, 0.279, (1.545, 56.1)),  # 1
    (-5.892, -0.031, None),
    (0.0, 0.131, None),  # 3: stop
    (-3.035, 0.475, (1.534, 55.9)),
    (-2.217, 0.087, None),  # 5
    (2.023, 0.24, (1.66, 20.4)),
    (1.948, 0.436, None),
    (-1.133, 0.28, (1.639, 23.5)),
    (-2.302, 0.03, None),
    (29.502, 0.803, (1.544, 56)),  # 10
    (-0.644, 0.03, None),
    (5.898, 0.416, (1.544, 56)),
    (0.638, 0.8, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.367, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (10.12, -1.3549e-01, -2.0888e-01, 2.7495e-01, -6.9544e-01, 9.3635e-01, -3.7269e-01, 0.0),
    2: (-13.224, -9.3553e-02, -1.5356e-01, 1.3343e-01, 1.2684e-01, -2.7702e-01, 2.4875e-01, 0.0),
    4: (4.0432, 1.4308e-01, -3.712e-01, 1.0242e+00, -2.5298e+00, 4.0324e+00, -4.1285e+00, 1.5389e+00),
    5: (2.8343, -1.1791e-01, -5.9273e-02, 3.8538e-03, 7.5575e-01, -2.368e+00, 2.6984e+00, -1.2055e+00),
    6: (-35.693, 1.9245e-01, -1.5582e+00, 3.2334e+00, -4.7826e+00, 4.0604e+00, -1.5523e+00, 1.7002e-01),
    7: (-2.7423, 9.0772e-03, -5.1552e-01, 9.5003e-01, -1.029e+00, 7.3192e-01, -3.1044e-01, 5.4741e-02),
    8: (-5.3274, 3.5841e-02, -5.1164e-01, 1.1875e+00, -9.2783e-01, 2.0612e-01, 7.678e-02, -3.4204e-02),
    9: (-62.28, -2.592e-01, 7.0873e-01, -1.5487e+00, 1.8943e+00, -1.3584e+00, 5.4158e-01, -9.0173e-02),
    10: (90.0, -1.7819e-01, 4.9242e-01, -6.2226e-01, 4.7364e-01, -2.1704e-01, 5.4113e-02, -5.6893e-03),
    11: (-3.4807, -1.2153e-01, -1.4654e-03, 2.8307e-01, -2.4938e-01, 9.3518e-02, -1.6877e-02, 1.205e-03),
    12: (-6.9627, -5.9481e-02, 4.1086e-02, -4.614e-02, 2.1967e-02, -4.8921e-03, 5.2188e-04, -2.1617e-05),
    13: (-5.3122, -4.5386e-02, 1.4551e-02, -5.8218e-03, 1.4837e-03, -2.1697e-04, 1.6256e-05, -4.7676e-07),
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
