"""US4673258A/embodiment-1: camera lens, 8 elements, 102.5 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 102.5 / 4.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.096, 2.2, (1.80518, 25.43)),  # 1
    (44.325, 1.3, None),
    (46.36, 6.1, (1.62041, 60.29)),
    (798.824, 3.5, None),
    (-85.141, 1.5, (1.713, 53.93)),  # 5
    (88.239, 2.0, (1.80518, 25.43)),
    (617.791, 36.47, None),
    (0.0, 1.599, None),  # 8: stop
    (55.51, 1.6, (1.84666, 23.83)),
    (28.939, 1.1, None),  # 10
    (32.136, 4.5, (1.72, 52.14)),
    (-82.898, 31.132, None),
    (220.759, 4.0, (1.67339, 29.25)),
    (-30.975, 1.5, (1.744, 44.93)),
    (41.862, 38.5922, None),  # 15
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
