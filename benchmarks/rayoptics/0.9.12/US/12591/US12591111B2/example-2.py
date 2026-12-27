"""US12591111B2/example-2: camera lens, 9 elements, 6.779 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6.779 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.736, 0.913, (1.546, 56)),  # 1: stop
    (12.06, 0.065, None),
    (11.75, 0.296, (1.546, 56)),
    (15.278, 0.062, None),
    (9.526, 0.24, (1.677, 19.2)),  # 5
    (4.734, 0.46, None),
    (-108.003, 0.309, (1.546, 56)),
    (-82.587, 0.271, None),
    (32.856, 0.375, (1.667, 20.4)),
    (15.616, 0.569, None),  # 10
    (9.574, 0.498, (1.57, 37.4)),
    (13.603, 0.552, None),
    (3.677, 0.42, (1.546, 56)),
    (19.242, 0.09, None),
    (19.402, 0.401, (1.57, 37.4)),  # 15
    (16.481, 0.75, None),
    (6.114, 0.49, (1.546, 56)),
    (2.013, 0.37, None),
    (0.0, 0.11, (1.518, 64.2)),
    (0.0, 0.79, None),  # 20
]

CONICS = {
    7: -94.0701,
    8: 94.7821,
    9: 26.7287,
    10: -10.3246,
    11: -26.8951,
    12: -94.9971,
    13: -4.5669,
    14: -26.6451,
    15: -44.4683,
    16: 11.6714,
    17: -86.9396,
    18: -7.0478,
}  # by surface

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13, 8: 15, 9: 17}  # number: front surface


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
        if number in CONICS:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=CONICS[number])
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
