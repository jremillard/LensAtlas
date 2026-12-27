"""US11262545B2/embodiment-5: telephoto lens, 6 elements, 14.46 mm, f/3.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 14.46 / 3.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.82, None),  # 1
    (3.194, 2.003, (1.545, 56.1)),
    (32.573, 0.151, None),
    (9.678, 0.359, (1.614, 26)),
    (2.632, 0.113, None),  # 5
    (4.457, 0.96, (1.488, 70.4)),
    (-20.886, 0.353, None),
    (0.0, 0.213, None),  # 8: stop
    (-28.341, 0.521, (1.544, 56)),
    (4.538, 0.732, None),  # 10
    (-8.132, 0.452, (1.669, 19.5)),
    (-4.492, 0.345, None),
    (-7.701, 0.3, (1.544, 56)),
    (-23.818, 0.64, None),
    (0.0, 0.21, (1.517, 64.2)),  # 15
    (0.0, 5.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.54787, -9.9427e-04, -3.806e-04, 5.7651e-05, -1.44e-05, 8.9748e-07, 0.0, 0.0),
    3: (10.0, 1.1258e-02, -3.016e-03, 1.6867e-03, -5.3336e-04, 8.3214e-05, 0.0, 0.0),
    4: (24.876, -3.9521e-02, 1.9312e-02, -7.8124e-03, 1.7167e-03, -1.8886e-04, 0.0, 0.0),
    5: (1.0802, -6.2335e-02, 2.7291e-02, -1.3208e-02, 3.4641e-03, -5.4031e-04, 0.0, 0.0),
    9: (-1.0, -4.3195e-03, 1.0287e-02, -8.7703e-04, -1.2831e-03, 2.3728e-04, 0.0, 0.0),
    10: (8.1452, -5.9677e-03, -1.5061e-03, 4.7083e-03, -2.5235e-03, -1.3053e-04, 0.0, 0.0),
    11: (24.568, 2.8973e-02, -5.7534e-02, 4.3754e-02, -1.9271e-02, 3.9923e-03, -1.5165e-04, 0.0),
    12: (-1.0, 4.1168e-02, -7.895e-02, 6.0197e-02, -2.5381e-02, 4.5783e-03, -1.3696e-04, 0.0),
    13: (13.462, -1.1998e-02, -7.4282e-02, 6.9102e-02, -3.0083e-02, 4.9153e-03, -3.6555e-04, 6.9239e-05),
    14: (-21.853, -4.4266e-02, -1.7973e-02, 1.7757e-02, -4.2558e-03, -2.1862e-03, 1.1773e-03, -1.5742e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11, 6: 13}  # number: front surface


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
