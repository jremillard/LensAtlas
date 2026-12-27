"""US12782688B2/embodiment-2: wide-angle lens, 9 elements, 6.18 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.18 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-201.4075, 0.95, (1.497, 81.6)),  # 1
    (5.1473, 2.283, None),
    (-21.0249, 1.218, (1.661, 20.3)),
    (100.0, 1.079, None),
    (0.0, 0.339, None),  # 5: stop
    (66.6667, 0.95, (1.847, 23.8)),
    (-52.8744, 1.457, None),
    (-70.0919, 2.157, (1.729, 54.7)),
    (-9.434, -1.219, None),
    (0.0, 3.071, None),  # 10
    (40.683, 2.464, (1.64, 60.2)),
    (-14.9379, 1.318, None),
    (22.3156, 4.481, (1.544, 56)),
    (-6.8163, 0.03, (1.485, 53.2)),
    (-6.8163, 0.963, (1.697, 16.3)),  # 15
    (164.037, 1.968, None),
    (9.8559, 2.269, (1.697, 16.3)),
    (10.3679, 1.0, None),
    (0.0, 0.9, (1.517, 64.2)),
    (0.0, 1.313, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (31.1574, 6.131e-04, 2.689e-04, -9.516e-05, 1.747e-05, -1.722e-06, 8.489e-08, -1.551e-09),
    4: (90.0, 7.517e-04, 4.008e-04, -1.52e-04, 2.904e-05, -2.926e-06, 1.388e-07, -2.13e-09),
    13: (13.1944, -1.131e-04, 9.27e-06, -7.595e-07, 2.47e-08, -4.357e-10, 0.0, 0.0),
    14: (0.497908, 2.405e-03, -2.527e-04, 1.944e-05, -7.194e-07, 1.323e-08, -8.386e-11, 0.0),
    15: (0.497908, 2.405e-03, -2.527e-04, 1.944e-05, -7.194e-07, 1.323e-08, -8.386e-11, 0.0),
    16: (90.0, -6.731e-04, 1.215e-05, 3.295e-07, 2.387e-08, -1.833e-09, 2.047e-11, 0.0),
    17: (-11.4417, -1.84e-03, -3.652e-05, 1.02e-06, 6.996e-08, -1.391e-09, -3.622e-11, -3.075e-13),
    18: (-13.5967, -1.374e-03, -4.042e-05, 3.053e-06, -2.855e-08, -2.237e-09, 8.053e-11, -1.058e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 11, 6: 13, 8: 15, 9: 17}  # number: front surface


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
