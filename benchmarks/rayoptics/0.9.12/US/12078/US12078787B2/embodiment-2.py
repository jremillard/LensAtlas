"""US12078787B2/embodiment-2: telephoto lens, 5 elements, 22.65 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 22.65 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.931, 2.1, (1.545, 56.1)),  # 1
    (-49.501, 0.08, None),
    (29.237, 1.14, (1.544, 56)),
    (5532.41, 0.061, None),
    (13.387, 2.04, (1.669, 19.5)),  # 5
    (5.75, 0.63, None),
    (0.0, 1.346, None),  # 7: stop
    (-3.461, 1.423, (1.544, 56)),
    (-3.696, 0.1, None),
    (15.929, 1.011, (1.679, 18.4)),  # 10
    (17.906, 12.644, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 2.148, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.71433, -7.3747e-05, 1.522e-05, 4.6101e-07, -3.1339e-08, -2.824e-09, 1.5785e-10),
    2: (50.0, -1.5804e-03, 5.5376e-04, -6.9842e-05, 4.0945e-06, -1.1814e-07, 1.4708e-09),
    3: (-14.552, -8.5282e-04, 3.9773e-04, -4.6094e-05, 1.3853e-06, 1.9122e-08, -1.0083e-09),
    4: (99.0, 7.863e-04, -5.6984e-05, 2.0659e-05, -4.0364e-06, 2.5206e-07, -5.2301e-09),
    5: (-36.695, -2.809e-04, 3.2569e-05, -4.5307e-07, -2.4342e-06, 2.3804e-07, -6.7003e-09),
    6: (-1.5332, -3.2375e-03, 3.1821e-04, -5.3124e-05, -1.3794e-06, 6.1168e-07, -2.7793e-08),
    8: (-0.052879, 8.5702e-03, -9.6858e-05, -6.275e-06, -4.3138e-06, 8.6704e-07, -3.2439e-08),
    9: (-2.5255, 6.0099e-04, 2.7421e-04, -6.0222e-05, 3.8035e-06, -4.7167e-08, -2.4646e-09),
    10: (6.294, -6.0479e-03, 6.1628e-04, -5.619e-05, 5.8305e-07, 2.2792e-08, 1.5383e-09),
    11: (-21.745, -6.8521e-03, 8.1173e-04, -6.7211e-05, 1.0914e-06, 1.1745e-07, -4.3611e-09),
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
