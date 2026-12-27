"""US11899172B2/embodiment-7: miniature camera lens, 5 elements, 3.41 mm, f/1.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 350.0
STOP = 5
EPD = 3.41 / 1.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.971, 0.33, (1.64, 19.5)),  # 1
    (-1.676, 0.03, None),
    (2.198, 0.58, (1.64, 19.5)),
    (1.802, 0.181, None),
    (0.0, 0.64, None),  # 5: stop
    (3.07, 1.018, (1.64, 19.5)),
    (-9.182, 0.86, None),
    (-0.99, 0.37, (1.64, 19.5)),
    (-1.202, -0.138, None),
    (0.0, 0.181, None),  # 10
    (1.472, 0.52, (1.64, 19.5)),
    (1.366, 0.847, None),
    (0.0, 0.21, (1.508, 64.2)),
    (0.0, 0.151, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-6.4309, 2.9576e-02, -1.7964e-02, 2.8641e-02, -1.7118e-02, 5.4594e-03, -9.7196e-04, 9.0565e-05, -3.4952e-06, 0.0),
    2: (-4.975, 5.3785e-02, -5.041e-02, 8.1873e-02, -6.8632e-02, 3.6945e-02, -1.2491e-02, 2.4029e-03, -1.9756e-04, 0.0),
    3: (-15.26, 9.7342e-02, -1.3748e-01, 1.5318e-01, -1.1831e-01, 5.9919e-02, -1.9072e-02, 3.4528e-03, -2.7295e-04, 0.0),
    4: (-9.5622, -3.4824e-02, 2.7714e-02, -3.673e-02, 3.0722e-02, -1.704e-02, 5.7782e-03, -1.0799e-03, 8.4089e-05, 0.0),
    6: (1.4268, -1.8778e-02, -8.6802e-03, 1.3073e-02, -1.7992e-02, 1.2559e-02, -5.3583e-03, 1.2156e-03, -1.0832e-04, 0.0),
    7: (-14.659, -1.6195e-02, 6.992e-03, -1.8484e-02, 1.3434e-02, -6.3446e-03, 2.0563e-03, -3.9796e-04, 3.4339e-05, 0.0),
    8: (-1.0003, 2.2166e-01, -4.5207e-01, 4.9657e-01, -2.462e-01, 4.1382e-02, 1.328e-02, -7.9168e-03, 1.4913e-03, -1.0293e-04),
    9: (-1.0, 2.7227e-04, 7.3756e-02, -1.746e-01, 2.3953e-01, -1.6051e-01, 6.0227e-02, -1.315e-02, 1.5719e-03, -7.9792e-05),
    11: (-1.6752, -2.4297e-01, 2.2265e-01, -1.6397e-01, 8.6151e-02, -3.1227e-02, 7.5284e-03, -1.1452e-03, 9.8971e-05, -3.6851e-06),
    12: (-0.73802, -2.3959e-01, 1.4912e-01, -8.4888e-02, 3.4791e-02, -9.9351e-03, 1.8991e-03, -2.3117e-04, 1.6176e-05, -4.9648e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
