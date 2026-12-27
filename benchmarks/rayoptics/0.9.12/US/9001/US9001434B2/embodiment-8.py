"""US9001434B2/embodiment-8: miniature camera lens, 6 elements, 9.41 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 9.41 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (5.646, 1.529, (1.587, 59.5)),  # 1
    (24.048, 0.059, None),
    (0.0, 0.857, None),  # 3: stop
    (10.778, 0.4, (1.64, 23.3)),
    (6.006, 0.343, None),  # 5
    (18.735, 1.866, (1.535, 55.7)),
    (-5.903, 0.656, None),
    (-1.693, 0.79, (1.64, 23.3)),
    (-2.652, 0.156, None),
    (4.603, 1.578, (1.535, 55.7)),  # 10
    (0.0, 0.892, None),
    (-13.87, 2.374, (1.544, 55.9)),
    (8.12, 0.8, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.9, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.32504, 6.8875e-06, 0.0, 0.0, 0.0, 0.0, 0.0, -7.4977e-10),
    2: (-42.514, -1.2393e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 0.0, -1.6378e-05, -4.8234e-06, 3.6809e-06, -2.4174e-08, -1.2473e-08, 0.0),
    4: (-43.05, -6.6525e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.8936, -1.1454e-02, 0.0, 0.0, -1.4269e-06, -1.1517e-05, 0.0, 0.0),
    6: (3.9145, -3.1021e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0595, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-3.743, -5.5142e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-4.244, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-11.568, -3.2984e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-1.0, -3.4041e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (1.7389, -1.9452e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-1.18093, -3.3709e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
