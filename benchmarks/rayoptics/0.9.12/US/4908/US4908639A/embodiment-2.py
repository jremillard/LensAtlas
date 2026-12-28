"""US4908639A/embodiment-2: telephoto lens, 7 elements, 135 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 135 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (58, 14.5, (1.620409, 60.14)),  # 1
    (-569.905, 3.0, (1.648311, 33.75)),
    (897.932, 10.0, None),
    (44.435, 8.0, (1.713, 53.93)),
    (100.005, 2.6, None),  # 5
    (626.47, 3.0, (1.749501, 35.19)),
    (32.305, 9.11, None),
    (0.0, 28.1782, None),  # 8: stop
    (-40.174, 3.0, (1.68893, 31.08)),
    (-2506.608, 7.0, None),  # 10
    (-412.962, 5.0, (1.76684, 46.8)),
    (-58.526, 0.2, None),
    (165.943, 4.0, (1.796681, 45.37)),
    (-136.822, 61.145, None),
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
