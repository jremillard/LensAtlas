"""US12320959B2/example-8: camera lens, 5 elements, 2.44 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.44 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.7128, 0.4203, (1.62, 23.5)),
    (4.3151, 0.2421, None),
    (-10.5328, 0.22, (1.63, 20.4)),
    (-21.8161, 0.2235, None),  # 5
    (3.815, 0.3549, (1.63, 20.4)),
    (186.6171, 0.2448, None),
    (-1.3411, 0.6649, (1.62, 23.5)),
    (-0.9309, 0.03, None),
    (1.4358, 0.4867, (1.62, 23.5)),  # 10
    (0.8085, 0.5397, None),
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.2631, None),
]

CONICS = {
    2: -1.856,
    3: -95.5881,
    4: 92.6518,
    5: 99.0,
    6: -20.7715,
    7: 99.0,
    8: 0.0215,
    9: -1.8511,
    10: -0.6412,
    11: -3.6464,
}  # by surface

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
