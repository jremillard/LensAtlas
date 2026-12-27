"""US12591111B2/example-5: camera lens, 9 elements, 6.892 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6.892 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.733, 0.93, (1.546, 56)),  # 1: stop
    (12.395, 0.066, None),
    (12.018, 0.28, (1.546, 56)),
    (14.454, 0.053, None),
    (9.129, 0.26, (1.687, 18.4)),  # 5
    (4.769, 0.467, None),
    (-54.759, 0.333, (1.546, 56)),
    (-53.114, 0.276, None),
    (58.921, 0.4, (1.667, 20.4)),
    (21.238, 0.589, None),  # 10
    (11.22, 0.493, (1.57, 37.4)),
    (15.372, 0.516, None),
    (3.613, 0.446, (1.546, 56)),
    (13.295, 0.09, None),
    (17.0, 0.38, (1.57, 37.4)),  # 15
    (16.313, 0.766, None),
    (6.03, 0.501, (1.546, 56)),
    (2.031, 0.37, None),
    (0.0, 0.11, (1.518, 64.2)),
    (0.0, 0.79, None),  # 20
]

CONICS = {
    7: 94.9813,
    8: 24.4712,
    9: 1.6345,
    10: -5.5726,
    11: -31.7127,
    12: -81.9689,
    13: -4.4171,
    14: -29.8505,
    15: -36.3656,
    16: 11.9405,
    17: -72.7544,
    18: -6.9289,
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
