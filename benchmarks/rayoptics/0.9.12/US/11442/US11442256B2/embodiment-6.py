"""US11442256B2/embodiment-6: camera lens, 5 elements, 14.01 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 14.01 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.559, None),  # 1: stop
    (3.06, 2.1, (1.545, 56.1)),
    (71.72, 0.166, None),
    (9.39, 0.3, (1.639, 23.5)),
    (2.726, 0.618, None),  # 5
    (7.005, 1.266, (1.544, 56)),
    (18.391, 0.125, None),
    (0.0, 0.15, None),
    (-10.072, 0.79, (1.669, 19.4)),
    (-4.358, 0.057, None),  # 10
    (-9.432, 0.928, (1.559, 40.4)),
    (6.756, 0.64, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 5.306, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.57044, -1.5539e-03, -1.2602e-04, -8.0652e-05, 2.3159e-05, -2.5066e-06, 0.0, 0.0),
    3: (10.0, 1.1602e-02, -9.0853e-03, 8.3808e-03, -2.592e-03, 3.1497e-04, 0.0, 0.0),
    4: (17.385, -1.8813e-02, -6.1298e-03, 2.1748e-02, -1.345e-02, 3.3143e-03, -3.2407e-04, 0.0),
    5: (1.0147, -3.1823e-02, 5.255e-03, 2.2321e-02, -1.332e-02, 1.816e-03, 0.0, 0.0),
    6: (13.445, -1.4957e-02, 5.316e-04, 1.828e-02, -1.0988e-02, 2.9583e-03, -3.7127e-04, 0.0),
    7: (0.0, -2.6739e-02, -2.8222e-02, 6.391e-02, -4.4781e-02, 1.6115e-02, -2.4754e-03, 0.0),
    9: (18.451, 5.9375e-03, -4.7134e-02, 7.3023e-02, -4.9085e-02, 1.6746e-02, -2.4504e-03, -2.3443e-05),
    10: (-1.1596, 9.8345e-03, -9.1286e-02, 1.3874e-01, -1.0929e-01, 5.0454e-02, -1.2941e-02, 1.3904e-03),
    11: (19.75, -2.3743e-02, -8.7564e-02, 1.4627e-01, -1.1703e-01, 5.4758e-02, -1.4107e-02, 1.5213e-03),
    12: (-6.0971, -1.776e-02, 4.1786e-03, 9.1041e-04, -4.5952e-04, -1.2597e-04, 1.1426e-04, -1.9505e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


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
