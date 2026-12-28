"""US5623371A/example-1: camera lens, 9 elements, 51.25 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 51.25 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-39.2667, 1.7, (1.74077, 27.79)),  # 1
    (-78.065, 0.14, None),
    (52.2906, 3.399, (1.83481, 42.72)),
    (-71.9177, 2.0797, None),
    (24.7464, 2.694, (1.83481, 42.72)),  # 5
    (49.8603, 0.84, None),
    (451.2577, 1.15, (1.57501, 41.49)),
    (17.4021, 3.8711, None),
    (0.0, 5.14, None),  # 9: stop
    (-14.452, 1.45, (1.69895, 30.12)),  # 10
    (-653.482, 4.094, (1.7725, 49.6)),
    (-20.0807, 0.298, None),
    (-108.7353, 2.382, (1.83481, 42.72)),
    (-34.3854, 0.83, None),
    (-60.7588, 4.977, (1.58144, 40.77)),  # 15
    (-21.6357, 0.554, None),
    (-21.4059, 1.9, (1.834, 37.17)),
    (-38.0724, 38.5015, None),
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
