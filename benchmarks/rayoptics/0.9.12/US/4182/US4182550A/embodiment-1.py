"""US4182550A/embodiment-1: camera lens, 7 elements, 100 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 1.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (88.05, 11.0, (1.7885, 45.7)),  # 1
    (404.87, 0.44, None),
    (51.06, 10.0, (1.7856, 42.8)),
    (80.1, 3.7, None),
    (99.43, 3.6, (1.7174, 29.4)),  # 5
    (33.09, 16.0, None),
    (0.0, 16.13, None),  # 7: stop
    (-35.98, 3.5, (1.7618, 26.6)),
    (519.44, 16.7, (1.7885, 45.7)),
    (-59.97, 0.3, None),  # 10
    (-335.5, 10.4, (1.7885, 45.7)),
    (-71.84, 0.31, None),
    (208.23, 5.5, (1.7495, 50.1)),
    (-513.55, 71.9, None),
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
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
