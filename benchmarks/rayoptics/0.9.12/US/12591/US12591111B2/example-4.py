"""US12591111B2/example-4: camera lens, 9 elements, 6.878 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6.878 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.736, 0.904, (1.546, 56)),  # 1: stop
    (12.08, 0.066, None),
    (11.749, 0.293, (1.546, 56)),
    (15.11, 0.063, None),
    (9.422, 0.242, (1.677, 19.2)),  # 5
    (4.734, 0.465, None),
    (-68.855, 0.31, (1.546, 56)),
    (-58.708, 0.274, None),
    (50.719, 0.4, (1.667, 20.4)),
    (18.805, 0.59, None),  # 10
    (10.245, 0.492, (1.57, 37.4)),
    (14.366, 0.529, None),
    (3.614, 0.435, (1.546, 56)),
    (13.462, 0.101, None),
    (17.0, 0.399, (1.57, 37.4)),  # 15
    (16.313, 0.772, None),
    (5.898, 0.501, (1.546, 56)),
    (2.015, 0.37, None),
    (0.0, 0.11, (1.518, 64.2)),
    (0.0, 0.792, None),  # 20
]

CONICS = {
    7: -94.953,
    8: 94.9983,
    9: 24.059,
    10: -8.4366,
    11: -29.5969,
    12: -85.9421,
    13: -4.3972,
    14: -34.259,
    15: -41.524,
    16: 11.8947,
    17: -78.849,
    18: -6.9928,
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
