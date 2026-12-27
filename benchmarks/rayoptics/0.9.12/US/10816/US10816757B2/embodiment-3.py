"""US10816757B2/embodiment-3: camera lens, 5 elements, 4.86 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 600.0
STOP = 5
EPD = 4.86 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.25290317, 0.6, (1.66672, 48.4005)),  # 1
    (3.288228207, 2.73, None),
    (6.911075634, 1.844, (1.788, 47.4726)),
    (-26.33326815, -0.05, None),
    (0.0, 2.993, None),  # 5: stop
    (-7.963433956, 0.913, (1.5112, 56.7745)),
    (-3.833597762, 0.05, None),
    (5.973103164, 4.3, (1.66672, 48.4005)),
    (-3.3986229, 0.002, None),
    (-3.3986229, 0.805, (1.92285, 18.8915)),  # 10
    (11.9047619, 0.6, None),
    (0.0, 0.61, (1.517, 23.89)),
    (0.0, 0.773, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-9.543304, -2.236423e-03, -1.821251e-03, 9.915869e-04, -2.513134e-04, 1.591844e-05, 2.579094e-06, -3.361716e-07),
    7: (-1.1571941, 2.502012e-03, -2.178397e-03, 1.104085e-03, -2.795099e-04, 3.045933e-05, -8.023697e-07, -6.363948e-08),
    8: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
