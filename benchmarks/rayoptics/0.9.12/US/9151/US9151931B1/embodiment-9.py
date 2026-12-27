"""US9151931B1/embodiment-9: miniature camera lens, 5 elements, 4.26 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.26 / 2.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.308, None),  # 1: stop
    (1.64, 0.505, (1.544, 55.9)),
    (44.874, 0.102, None),
    (17.007, 0.241, (1.64, 23.3)),
    (2.765, 0.475, None),  # 5
    (-8.902, 0.751, (1.53, 55.8)),
    (-10.33, 0.338, None),
    (2.29, 0.392, (1.544, 55.9)),
    (0.0, 0.955, None),
    (-2.519, 0.428, (1.53, 55.8)),  # 10
    (5.636, 0.3, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.268, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.32741, 2.8699e-04, 6.5559e-03, 1.2051e-04, 4.6752e-03, 6.5874e-03, 4.1758e-03, -9.2822e-03),
    3: (-1.0, 3.3699e-03, 1.8296e-02, 1.0272e-02, -1.1594e-02, -1.2557e-03, -9.0489e-03, -1.1984e-02),
    4: (-1.0, -2.6296e-02, 6.1647e-02, -2.2649e-02, -4.3108e-02, 2.5452e-03, 1.52e-02, -2.6291e-02),
    5: (1.5555, -3.9374e-03, 6.4789e-02, -1.3981e-02, -2.8004e-03, -1.263e-03, -9.435e-03, 1.7799e-02),
    6: (12.505, -1.2729e-01, 1.293e-01, -2.286e-01, 1.0725e-01, 1.6053e-01, -2.4388e-01, 1.0223e-01),
    7: (24.551, -2.7046e-01, 2.5622e-01, -3.7035e-01, 3.8367e-01, -2.4617e-01, 8.4044e-02, -1.1443e-02),
    8: (-8.0026, -6.5216e-02, 7.306e-02, -1.044e-01, 7.3587e-02, -3.1191e-02, 7.3414e-03, -7.2716e-04),
    9: (0.0, 4.5282e-02, -3.0939e-03, -1.9231e-02, 1.0761e-02, -2.5984e-03, 3.0454e-04, -1.4356e-05),
    10: (-0.29051, -5.4318e-02, 3.5047e-02, -3.9087e-03, -6.0924e-04, 2.0493e-04, -2.0228e-05, 7.2343e-07),
    11: (2.0369, -6.5725e-02, 2.1209e-02, -5.9471e-03, 1.0318e-03, -1.1884e-04, 8.9608e-06, -3.1145e-07),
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
