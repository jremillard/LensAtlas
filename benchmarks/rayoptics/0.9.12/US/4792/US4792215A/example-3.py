"""US4792215A/example-3: camera lens, 7 elements, 36 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 36 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (93.72, 1.98, (1.834, 37.2)),  # 1
    (28.7, 4.24, None),
    (69.12, 1.88, (1.8061, 40.9)),
    (33.15, 2.95, None),
    (31.885, 5.37, (1.80518, 25.4)),  # 5
    (89.072, 40.341, None),
    (0.0, 0.77, None),  # 7: stop
    (39.6, 3.5, (1.744, 44.7)),
    (-132.321, 0.1, None),
    (21.2, 4.04, (1.65844, 50.9)),  # 10
    (193.485, 0.64, None),
    (-206.849, 6.04, (1.80518, 25.4)),
    (16.57, 6.7, None),
    (-92.459, 2.23, (1.58144, 40.8)),
    (-28.475, 42.3869, None),  # 15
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
