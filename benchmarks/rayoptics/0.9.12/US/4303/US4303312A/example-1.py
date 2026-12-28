"""US4303312A/example-1: camera lens, 15 elements, 72.15 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 72.15 / 3.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (89.123, 3.8, (1.80517, 25.43)),  # 1
    (53.858, 7.8, (1.5168, 64.17)),
    (199.522, 0.1, None),
    (81.163, 7.0, (1.52341, 51.49)),
    (-956.76, 1.2, None),  # 5
    (-446.7, 1.6, (1.691, 54.71)),
    (31.851, 5.5, None),
    (-125.885, 2.5, (1.691, 54.71)),
    (112.204, 1.4, None),
    (50.844, 4.8, (1.6727, 32.21)),  # 10
    (-260.6, 35.672, None),
    (-66.834, 1.8, (1.691, 54.71)),
    (51.958, 4.5, (1.68893, 31.18)),
    (3073, 17.054, None),
    (118.844, 5.2, (1.61272, 58.63)),  # 15
    (-93.056, 0.1, None),
    (78.861, 4.8, (1.55232, 63.46)),
    (-370.55, 0.1, None),
    (52.703, 6.8, (1.48749, 70.41)),
    (-98.572, 2.7, (1.80518, 25.43)),  # 20
    (118.844, 2.4, None),
    (0.0, 25.6, None),  # 22: stop
    (39.809, 2.6, (1.54814, 45.75)),
    (35.737, 23.4, None),
    (84.744, 4.0, (1.54814, 45.75)),  # 25
    (-147.48, 3.7, None),
    (-35.479, 2.5, (1.61765, 55.14)),
    (-125.885, 49.18, None),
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
