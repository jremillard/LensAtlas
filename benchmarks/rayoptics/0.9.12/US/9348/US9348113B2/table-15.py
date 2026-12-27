"""US9348113B2/table-15: miniature camera lens, 7 elements, 4.596 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.596 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-7.63591, 0.511837, (1.607, 26.6)),  # 1
    (-8.26026, 0.563369, None),
    (0.0, 0.272998, None),  # 3: stop
    (-4.10286, 1.24021, (1.565, 58)),
    (-2.52281, 0.057642, None),  # 5
    (-2.43813, 0.416132, (1.65, 21.4)),
    (-2.78444, 0.05, None),
    (4.24762, 2.367965, (1.565, 58)),
    (-14.2246, 0.05, None),
    (20.25813, 0.2, (1.65, 21.4)),  # 10
    (3.41724, 0.527712, None),
    (9.26516, 1.344486, (1.565, 58)),
    (-7.5548, 1.851024, None),
    (-2.69118, 0.246626, (1.607, 26.6)),
    (-13.139, 0.15, None),  # 15
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, -0.01229, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-33.312145, 1.26272e-02, 1.29612e-03, -3.52645e-04, 3.52569e-05, 0.0, 0.0),
    2: (-50.0, 2.03915e-02, 1.44214e-03, -3.02866e-05, 1.35388e-05, 0.0, 0.0),
    4: (-0.332792, 4.18954e-03, -4.86569e-03, 7.1182e-04, -3.28977e-04, 0.0, 0.0),
    5: (0.043896, 3.10064e-03, -1.05746e-03, 1.31428e-04, -1.63946e-04, 0.0, 0.0),
    6: (-0.093202, 2.07007e-04, 1.64521e-03, -5.65034e-05, -1.51193e-04, 0.0, 0.0),
    7: (0.285506, 1.9495e-03, 1.349e-03, -1.42647e-05, -1.86006e-05, 0.0, 0.0),
    8: (-0.380699, -1.32802e-03, 1.29019e-04, 1.07233e-06, -2.0688e-06, 6.204e-08, 6.9355e-08),
    9: (10.93499, -1.67996e-03, -1.31982e-04, -3.1939e-06, 7.41371e-07, -1.68471e-07, -1.77237e-08),
    10: (19.290896, 1.12998e-03, -1.90833e-04, -3.15177e-05, -2.34346e-06, 1.15194e-07, 1.4532e-08),
    11: (-0.0723, -1.31585e-03, 1.6769e-04, 4.13457e-05, -1.30149e-06, -5.6158e-07, 1.94347e-07),
    12: (3.233085, 1.93655e-03, 3.82824e-04, 1.75911e-05, 1.94706e-06, 0.0, 0.0),
    13: (-11.778797, 2.30335e-03, 6.90805e-04, 1.4871e-05, -5.99541e-06, 0.0, 0.0),
    14: (0.194169, 2.04449e-03, 8.69537e-04, -2.69239e-04, 2.89014e-05, 1.71797e-06, -7.235e-07),
    15: (-50.0, 1.59526e-03, -1.68389e-03, 4.04352e-05, 9.78632e-07, -7.92755e-08, -1.35502e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
