"""US9753259B2/embodiment-6: camera lens, 6 elements, 2.444 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.444 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (64.73725, 1.769099, (1.497, 81.61)),  # 1
    (9.30979, 1.213527, None),
    (11.28133, 2.000545, (1.565, 58)),
    (2.44067, 3.539669, None),
    (8.99034, 8.952897, (2.00272, 19.32)),  # 5
    (5.81026, 0.853199, None),
    (0.0, 0.05, None),  # 7: stop
    (7.48448, 2.086861, (1.565, 58)),
    (-5.57661, 0.412171, None),
    (5.29685, 1.962138, (1.497, 81.61)),  # 10
    (-12.5586, 2.295313, None),
    (-45.7341, 3.48915, (1.65, 21.4)),
    (-7.93795, 0.5, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 0.025399, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.878141, 4.60534e-04, -7.14692e-06, -7.24993e-08, 4.04555e-10),
    4: (-0.744684, 8.6387e-04, -1.1438e-05, 2.81209e-06, -5.15683e-07),
    8: (11.901861, -6.39244e-03, -6.5314e-04, -1.88084e-05, -4.19272e-05),
    9: (-1.175121, -2.0682e-03, -1.82876e-04, 6.72122e-06, -4.91052e-06),
    12: (50.0, -6.20415e-03, -4.61478e-04, 3.45645e-06, -4.3286e-06),
    13: (-15.401579, -5.73797e-04, -8.18676e-05, -4.06629e-07, 5.29741e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
