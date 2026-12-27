"""US9989739B2/table-4: camera lens, 7 elements, 3.491 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.491 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (105.77466, 9.58, (1.497, 81.61)),  # 1
    (12.11435518, 7.742, None),
    (-70.65413744, 2.708, (1.497, 81.61)),
    (7.434004523, 7.852, None),
    (56.07965209, 16.902, (1.565, 58)),  # 5
    (-9.332657402, -1.348, None),
    (0.0, 1.398, None),  # 7: stop
    (9.088711127, 7.126, (1.497, 81.61)),
    (-20.68047362, 0.087, None),
    (29.19569482, 1.078, (1.65, 21.4)),  # 10
    (4.877550495, 1.209, None),
    (8.93068353, 3.657, (1.497, 81.61)),
    (-14.584666, 0.798, None),
    (27.97531686, 2.315, (1.65, 21.4)),
    (22.45260241, 1.0, None),  # 15
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.188, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-30.25326, -3.786096e-05, 1.177966e-06, -2.313949e-08, 5.969896e-10),
    6: (-3.20995, -1.886768e-04, 2.376604e-06, -3.547286e-08, 3.904922e-10),
    10: (-39.92218, -7.077328e-04, 1.045076e-06, 7.441971e-08, -1.937058e-09),
    11: (-1.116992, -7.151374e-04, -1.74849e-07, 4.489756e-07, -1.624121e-08),
    14: (33.02401, -1.30045e-03, -3.580369e-05, 5.810344e-08, -9.222662e-08),
    15: (-12.94042, -8.060898e-04, -5.180706e-05, -3.1549e-07, 3.187696e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
