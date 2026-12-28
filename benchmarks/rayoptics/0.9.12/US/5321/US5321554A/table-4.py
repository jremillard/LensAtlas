"""US5321554A/table-4: wide-angle lens, 12 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 100 / 2.8

CONICS = {2: -1.0}  # surface: conic constant

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1319.491, 9.868, (1.7481, 52.3)),  # 1
    (108.017, 82.236, None),
    (288.869, 23.026, (1.713, 53.93)),
    (147.353, 108.552, (1.59507, 35.51)),
    (-1375.554, 1.315, None),  # 5
    (187.777, 9.868, (1.6516, 58.5)),
    (99.315, 32.894, None),
    (212.517, 16.447, (1.7481, 52.3)),
    (83.032, 114.728, (1.62004, 36.27)),
    (217.92, 1.315, None),  # 10
    (146.295, 13.157, (1.5168, 64.1)),
    (-986.512, 12.17, None),
    (0.0, 12.172, None),  # 13: stop
    (120.646, 19.736, (1.5168, 64.1)),
    (-411.297, 6.578, (1.79668, 45.37)),  # 15
    (150.107, 11.184, None),
    (800.896, 4.605, (1.80384, 33.92)),
    (127.565, 34.21, (1.5168, 64.1)),
    (-136.158, 1.315, None),
    (589.798, 29.605, (1.5168, 64.1)),  # 20
    (-220.87, 248.442, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in CONICS:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=CONICS[number])
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
