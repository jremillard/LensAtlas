"""US12638658B2/table-1: camera lens, 5 elements, 30.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 30.9 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 2.841, (1.723, 29.5)),  # 1: stop
    (0.0, 2.841, (1.723, 29.5)),
    (0.0, 2.524, None),
    (8.738, 1.548, (1.534, 55.7)),
    (-31.095, 0.213, None),  # 5
    (140.843, 0.8, (1.615, 26)),
    (11.25, 9.35, None),
    (7.261, 1.098, (1.671, 19.2)),
    (19.869, 0.3, None),
    (32.049, 1.181, (1.615, 26)),  # 10
    (4.391, 0.249, None),
    (7.266, 0.869, (1.546, 56.1)),
    (13.124, 1.0, None),
    (0.0, 0.2, (1.55, 30)),
    (0.0, 0.7, (1.333, 90)),  # 15
    (0.0, 0.1, (1.55, 30)),
    (0.0, 8.0, None),
    (0.0, 0.11, (1.519, 64.2)),
    (0.0, 2.762, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (-0.737, 3.729e-05, -1.321e-07, -7.755e-08, -6.543e-09, -4.971e-10, -3.133e-11, -2.28e-12, -2.11e-13, -2.094e-14),
    5: (-3.266, 1.439e-04, -1.491e-06, -1.191e-07, -1.073e-08, -1.027e-09, -8.856e-11, -6.24e-12, -3.167e-13, 6.563e-15),
    6: (-85.696, -2.448e-04, 8.942e-06, 3.365e-08, -3.468e-10, -3.028e-11, 1.123e-11, 5.686e-13, -5.776e-14, -5.572e-14),
    7: (0.373, -4.43e-04, 5.76e-06, -4.768e-08, 3.054e-08, 2.042e-09, 1.637e-10, -7.687e-13, -6.511e-13, -1.804e-13),
    8: (0.412, -3.838e-04, 6.445e-06, -2.24e-07, 1.833e-07, 2.723e-08, 4.713e-09, 6.781e-10, -2.19e-11, -3.707e-14),
    9: (16.691, -5.397e-04, 3.382e-05, -4.984e-07, -6.511e-07, -7.766e-08, 1.08e-09, 1.17e-09, 1.315e-11, 4.003e-13),
    10: (85.47, -4.376e-04, -1.8e-05, -3.249e-06, -1.068e-06, -4.406e-07, 1.132e-09, 2.708e-10, 1.969e-12, 2.899e-13),
    11: (0.198, -7.341e-04, 3.249e-06, -1.648e-05, -6.052e-06, 4.79e-08, 1.142e-09, 1.417e-10, -1.886e-12, -6.327e-12),
    12: (-1.134, -1.4e-03, 2.984e-06, -5.628e-06, -7.418e-06, -3.85e-08, -3.223e-10, 3.002e-11, 7.095e-12, 1.507e-12),
    13: (-33.05, -3.155e-04, -8.303e-05, -3.425e-05, 1.862e-06, -6.532e-08, -2.509e-09, -2.136e-10, 8.87e-12, 5.04e-12),
}  # fmt: skip

ELEMENTS = {1: 4, 2: 6, 3: 8, 4: 10, 5: 12}  # number: front surface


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
