"""US12287458B2/embodiment-11: camera lens, 5 elements, 18.97 mm, f/3.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 18.97 / 3.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.997, 1.457, (1.544, 56)),  # 1
    (28.864, 0.4, None),
    (0.0, -0.3, None),  # 3: stop
    (8.688, 0.32, (1.679, 18.4)),
    (4.946, 4.395, None),  # 5
    (49.73, 0.475, (1.544, 56)),
    (6.576, 0.179, None),
    (177.395, 0.822, (1.669, 19.5)),
    (-13.267, 1.087, None),
    (19.024, 0.45, (1.634, 23.8)),  # 10
    (9.425, 5.0, None),
    (0.0, 0.439, (1.517, 64.2)),
    (0.0, 1.476, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.038964, 4.0284e-04, -2.7392e-05, 1.5616e-05, -2.821e-06, 3.1575e-07, -1.2488e-08, 0.0),
    2: (-84.186, 1.5079e-03, 5.2414e-06, 8.3956e-06, -7.2788e-07, -1.0642e-07, 1.0585e-08, 0.0),
    4: (-8.1521, -3.4913e-03, 1.0331e-03, -8.787e-05, 4.2836e-06, -3.3119e-07, 2.9078e-08, 0.0),
    5: (0.63113, -6.1885e-03, 1.2615e-03, -1.4377e-04, 1.9615e-05, -2.5505e-06, 1.8913e-07, 0.0),
    6: (-90.0, -2.0159e-02, 9.6566e-04, -2.0415e-04, 2.383e-05, -9.7472e-07, -5.3381e-07, 6.0757e-08),
    7: (-16.487, -1.0316e-02, 1.5518e-04, -4.1989e-05, 3.83e-06, -5.6849e-07, 4.1562e-08, 1.0048e-09),
    8: (50.0, 1.7782e-03, -2.9228e-04, 1.5507e-04, -1.2661e-05, 2.452e-07, -6.188e-10, 4.2731e-10),
    9: (-15.253, -4.6986e-04, -2.0556e-04, 1.7536e-04, -1.1688e-05, 1.1576e-06, -1.795e-07, 8.4679e-09),
    10: (12.708, -1.1219e-02, -1.5632e-04, 1.3442e-04, -1.8407e-05, 1.1206e-06, -4.2551e-08, 8.8227e-10),
    11: (-0.24801, -1.1516e-02, 4.1359e-04, 1.4652e-05, -1.2424e-06, -4.1362e-07, 4.6172e-08, -1.466e-09),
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
