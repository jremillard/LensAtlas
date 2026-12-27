"""US12591111B2/example-7: camera lens, 9 elements, 6.84 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6.84 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.737, 0.913, (1.546, 56)),  # 1: stop
    (12.091, 0.065, None),
    (11.766, 0.295, (1.546, 56)),
    (15.223, 0.059, None),
    (9.481, 0.242, (1.677, 19.2)),  # 5
    (4.748, 0.466, None),
    (-81.868, 0.318, (1.546, 56)),
    (-74.556, 0.273, None),
    (35.458, 0.375, (1.667, 20.4)),
    (16.466, 0.582, None),  # 10
    (9.971, 0.499, (1.57, 37.4)),
    (13.773, 0.538, None),
    (3.651, 0.432, (1.546, 56)),
    (12.801, 0.09, None),
    (13.9, 0.4, (1.57, 37.4)),  # 15
    (16.373, 0.765, None),
    (6.079, 0.494, (1.546, 56)),
    (2.021, 0.37, None),
    (0.0, 0.11, (1.518, 64.2)),
    (0.0, 0.793, None),  # 20
]

CONICS = {
    7: -81.4017,
    8: 87.7749,
    9: 24.2949,
    10: -10.337,
    11: -10.337,
    12: -90.0223,
    13: -4.414,
    14: -30.8854,
    15: -43.9068,
    16: 11.7047,
    17: 11.7047,
    18: -6.9742,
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
