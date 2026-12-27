"""US10215967B2/embodiment-2: miniature camera lens, 5 elements, 2.992 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.992 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (37.28355142, 7.626, (2.001, 29.13)),  # 1
    (6.432837885, 6.878, None),
    (-22.13007388, 14.559, (2.002, 19.32)),
    (-21.40167373, 5.335, None),
    (0.0, 2.398, None),  # 5: stop
    (8.216475952, 3.448, (1.497, 81.56)),
    (-17.28460176, 0.2, None),
    (5.643232228, 3.32, (1.497, 81.56)),
    (-7.804216348, 0.2, None),
    (-8.698915212, 1.39, (2.002, 19.32)),  # 10
    (15.15272318, 2.646, None),
    (0.0, 1.0, (1.517, 64.135)),
    (0.0, 0.972, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (-1.0001, 0.0, 0.0),
    2: (-1.0001, 0.0, 0.0),
    3: (-1.0, 7.051013e-03, 0.0),
    4: (-1.0, 2.111711e-04, 0.0),
    6: (-1.0, 3.167979e-04, 0.0),
    7: (-1.0, 1.692276e-04, 0.0),
    8: (-1.0, -1.968708e-04, 0.0),
    9: (-1.0, 1.601234e-03, 0.0),
    10: (-1.0, 3.571781e-04, 9.208944e-07),
    11: (-1.0, 8.994073e-04, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
