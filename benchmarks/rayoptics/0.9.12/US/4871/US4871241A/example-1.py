"""US4871241A/example-1: telephoto lens, 13 elements, 135 mm, f/4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 135 / 4.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (80.08, 4.59, (1.48749, 70.2)),  # 1
    (1080.03, 0.1, None),
    (85, 2.2, (1.80518, 25.4)),
    (53.5, 0.15, None),
    (55.555, 6.03, (1.497, 81.6)),  # 5
    (-533.185, 20.86, None),
    (-146.228, 1.28, (1.7725, 49.6)),
    (38.421, 2.11, (1.80518, 25.4)),
    (68.597, 2.56, None),
    (-50.31, 1.28, (1.7432, 49.3)),  # 10
    (32.535, 3.86, (1.80518, 25.4)),
    (267.123, 8.92, None),
    (132.321, 3.6, (1.7432, 49.3)),
    (-62.8, 0.1, None),
    (31.787, 7.76, (1.48749, 70.2)),  # 15
    (-35.19, 1.29, (1.80518, 25.4)),
    (152.991, 2.35, None),
    (0.0, 14.7, None),  # 18: stop
    (128.547, 3.71, (1.64769, 33.8)),
    (-47.616, 17.29, None),  # 20
    (-23, 1.2, (1.7859, 44.2)),
    (296.503, 3.0, (1.5927, 35.3)),
    (-60.96, 51.8754, None),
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
print(json.dumps(out))
