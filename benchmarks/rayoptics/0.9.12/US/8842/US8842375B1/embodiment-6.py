"""US8842375B1/embodiment-6: miniature camera lens, 5 elements, 3.92 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.92 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.769, 0.583, (1.555, 56.5)),  # 1
    (4.106, 0.107, None),
    (0.0, 0.28, None),  # 3: stop
    (2.512, 0.251, (1.64, 23.3)),
    (1.827, 0.167, None),  # 5
    (37.181, 0.667, (1.555, 56.5)),
    (-1.989, 0.18, None),
    (-1.372, 0.381, (1.64, 23.3)),
    (-2.152, 0.233, None),
    (2.5, 1.122, (1.555, 56.5)),  # 10
    (1.714, 0.649, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.335, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-3.4407, 7.9605e-02, -1.1558e-02, 1.9594e-02, -3.1238e-02, 3.1744e-02, -1.2319e-02, 0.0),
    2: (-2.0197, -1.65e-02, -2.0411e-02, 7.1979e-02, -1.0553e-01, 6.0794e-02, -1.3485e-02, 0.0),
    4: (-18.201, -5.5316e-02, -1.4829e-01, -2.4625e-02, 1.5455e-01, -1.2604e-01, 3.8939e-02, 0.0),
    5: (1.1217, -1.6565e-01, 2.623e-02, -1.5181e-01, 2.55e-01, -2.0419e-01, 5.68e-02, 0.0),
    6: (-1.0, 9.9478e-03, 2.3694e-02, 6.293e-02, -7.0981e-02, 1.4222e-02, 2.3302e-03, 0.0),
    7: (-10.979, -1.3139e-01, -6.5868e-02, 2.4238e-01, -1.1641e-01, 1.4057e-02, 7.1869e-04, 0.0),
    8: (-4.1469, 2.7484e-03, -4.2715e-01, 8.7541e-01, -6.6035e-01, 2.3115e-01, -3.1871e-02, 0.0),
    9: (-10.893, -2.7729e-01, 2.1623e-01, -8.4024e-02, 4.2296e-02, -1.514e-02, 1.9338e-03, 0.0),
    10: (-11.573, -2.9303e-01, 1.8984e-01, -8.7357e-02, 2.5968e-02, -3.835e-03, 1.7785e-04, 5.8018e-06),
    11: (-0.61914, -1.7867e-01, 7.1071e-02, -2.3459e-02, 5.1339e-03, -7.151e-04, 5.6591e-05, -1.9611e-06),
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
