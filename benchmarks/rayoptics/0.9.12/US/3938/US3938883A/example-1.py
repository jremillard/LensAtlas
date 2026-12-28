"""US3938883A/example-1: camera lens, 9 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (246.8, 19.2, (1.713, 54)),  # 1
    (604.7, 0.4, None),
    (103.5, 6.1, (1.62041, 60.3)),
    (43.6, 23.1, None),
    (183, 4.1, (1.7859, 44.2)),  # 5
    (47.5, 15.8, (1.6727, 32.1)),
    (172.8, 2.0, None),
    (111.4, 5.3, (1.6425, 58.4)),
    (53, 18.5, None),
    (113.5, 43.2, (1.7432, 49.4)),  # 10
    (-91.2, 4.7, None),
    (0.0, 6.0, None),  # 12: stop
    (-126.2, 16.0, (1.80518, 25.4)),
    (171.9, 5.5, None),
    (-563, 14.3, (1.52307, 58.4)),  # 15
    (-65.3, 0.4, None),
    (34680, 10.8, (1.6968, 55.7)),
    (-146.9, 166.5879, None),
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
