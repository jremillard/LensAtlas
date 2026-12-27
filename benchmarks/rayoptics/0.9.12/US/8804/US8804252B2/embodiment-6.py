"""US8804252B2/embodiment-6: miniature camera lens, 4 elements, 1.48 mm, f/1.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.48 / 1.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.145, None),  # 1: stop
    (0.73598, 0.39, (1.603, 38)),
    (2.73522, 0.053, None),
    (1.08457, 0.2, (1.65, 21.4)),
    (0.56436, 0.138, None),  # 5
    (31.1544, 0.351, (1.535, 56.3)),
    (-0.45441, 0.03, None),
    (-4.7244, 0.25, (1.535, 56.3)),
    (0.71251, 0.2, None),
    (0.0, 0.21, (1.517, 64.2)),  # 10
    (0.0, 0.128, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.04809, 7.40231e-01, 4.7416e-01, -1.16031e-01, 8.62705e+00, 0.0, 0.0, 0.0),
    3: (-63.5545, -6.51617e-01, -1.3783e+00, 3.00943e+01, -1.15877e+02, 0.0, 0.0, 0.0),
    4: (-20.0, -1.15056e+00, -2.76483e+01, 2.27942e+02, -9.32328e+02, 1.5913e+03, 0.0, 0.0),
    5: (0.174648, -2.18405e+00, -2.21203e+01, 1.21558e+02, -5.03908e+02, 1.05641e+03, 0.0, 0.0),
    6: (-37.8418, 1.50514e+00, -1.02063e+01, 5.52965e+01, -6.80588e+02, 2.75735e+03, 5.25313e+03, -4.12731e+04),
    7: (-5.58995, -2.03365e+00, 2.54784e+01, -1.41181e+02, 2.37333e+02, 3.04787e+03, -5.56996e+03, -2.41286e+04),
    8: (-90.0, -9.9623e-01, -3.25348e+00, 3.28722e+01, 8.1732e+01, -1.76714e+03, 1.21271e+04, -3.16383e+04),
    9: (0.328192, -5.50619e+00, 2.18542e+01, -8.0825e+01, 1.16797e+02, 2.16402e+02, -1.08771e+03, 9.16376e+02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
