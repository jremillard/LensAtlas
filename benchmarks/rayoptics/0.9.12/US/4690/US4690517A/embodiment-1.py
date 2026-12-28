"""US4690517A/embodiment-1: wide-angle lens, 12 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 100 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (194.441, 27.481, (1.62041, 60.4)),  # 1
    (496.499, 0.491, None),
    (135.475, 6.87, (1.7847, 26.1)),
    (54.154, 19.629, None),
    (95.25, 5.889, (1.713, 54)),  # 5
    (50.692, 18.648, None),
    (375.014, 15.703, (1.7552, 27.6)),
    (-147.513, 6.379, (1.77279, 49.4)),
    (58.69, 24.536, (1.62588, 35.6)),
    (0.0, 0.491, None),  # 10
    (161.67, 16.194, (1.6727, 32.2)),
    (-462.413, 7.852, None),
    (-441.788, 15.703, (1.58267, 46.5)),
    (-80.115, 2.2, None),
    (0.0, 13.994, None),  # 15: stop
    (-112.362, 22.083, (1.77279, 49.4)),
    (-69.443, 5.398, (1.7847, 26.1)),
    (264.223, 4.034, None),
    (-389.78, 10.796, (1.62041, 60.4)),
    (-85.215, 0.491, None),  # 20
    (472.174, 13.74, (1.62041, 60.4)),
    (-153.303, 186.3, None),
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
