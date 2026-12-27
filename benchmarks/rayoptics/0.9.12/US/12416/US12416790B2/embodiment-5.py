"""US12416790B2/embodiment-5: miniature camera lens, 5 elements, 2.9 mm, f/2.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.9 / 2.57

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.102, None),  # 1: stop
    (1.2134, 0.387, (1.545, 56.1)),
    (4.5297, 0.103, None),
    (-5.7852, 0.19, (1.66, 20.4)),
    (-15.0457, 0.058, None),  # 5
    (0.0, 0.115, None),
    (580.7771, 0.245, (1.544, 56)),
    (-9.5328, 0.576, None),
    (-84.4843, 0.402, (1.66, 20.4)),
    (21.3038, 0.03, None),  # 10
    (0.9546, 0.4, (1.544, 56)),
    (0.7655, 0.396, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.362, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (-0.968936, 2.76812151e-02, 2.25356563e-01, -2.13042205e+00, 8.36128297e+00, -2.00507711e+01, 1.84399696e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-28.9132, -8.32860007e-02, -4.4306722e-01, 1.8980866e+00, -1.39998284e+01, 3.55203641e+01, -2.45653512e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-89.9375, -7.65807615e-02, -6.97230633e-04, 5.15328216e-01, 7.12973725e+00, -8.50245854e+01, 3.17233202e+02, -3.74549375e+02, -1.17008708e+02, 3.53723121e+02, 0.0, 0.0, 0.0, 0.0),
    5: (-65.015, -5.55766056e-03, 3.75177297e-01, 2.83268375e-01, -2.70562647e-01, -1.18621407e+01, 4.97162705e+01, -4.87735876e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-90.0, -3.08680018e-01, -2.21451297e+00, 2.98521856e+01, -2.25346455e+02, 1.03056529e+03, -2.90080243e+03, 4.85251843e+03, -4.34509098e+03, 1.58270929e+03, 0.0, 0.0, 0.0, 0.0),
    8: (36.6697, -2.28217581e-01, -1.34798036e+00, 1.10317031e+01, -5.34936388e+01, 1.57815322e+02, -2.76351299e+02, 2.64525816e+02, -1.04361337e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-90.0, 3.9135632e-01, -1.02438647e+00, 1.66405077e-01, 5.02272661e+00, -1.58377017e+01, 2.43972251e+01, -2.15817173e+01, 1.08512862e+01, -2.8325824e+00, 2.95698394e-01, 0.0, 0.0, 0.0),
    10: (-88.2597, 1.02487956e-01, 1.22222595e-01, -1.63569439e+00, 4.49573139e+00, -7.13065194e+00, 7.20651199e+00, -4.74683947e+00, 2.01954248e+00, -5.32555798e-01, 7.88488434e-02, -4.99599819e-03, 0.0, 0.0),
    11: (-4.27464, -6.04285621e-01, 5.29477927e-01, -8.06059177e-01, 1.3681098e+00, -1.41516291e+00, 9.00320553e-01, -3.71688348e-01, 1.02156789e-01, -1.86263024e-02, 2.1694771e-03, -1.46380185e-04, 4.35780647e-06, 0.0),
    12: (-2.97569, -4.7951121e-01, 4.98711954e-01, -4.30683673e-01, 3.09359799e-01, -2.04125456e-01, 1.31179415e-01, -7.14715259e-02, 2.86487826e-02, -7.926264e-03, 1.46092078e-03, -1.70827176e-04, 1.14466575e-05, -3.34357712e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
