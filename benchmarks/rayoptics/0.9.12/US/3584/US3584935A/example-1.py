"""US3584935A/example-1: camera lens, 15 elements, 35.992 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 35.992 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (266, 2.8, (1.80518, 25.5)),  # 1
    (104.5, 7.4, (1.64, 60.2)),
    (0.0, 0.1, None),
    (64.25, 6.5, (1.62041, 60.3)),
    (191.282, 2.246, None),  # 5
    (501.01, 3.7, (1.80518, 25.5)),
    (-144.785, 1.5, (1.67003, 47.2)),
    (26.326, 6.8, None),
    (470.07, 1.5, (1.62041, 60.3)),
    (46.61, 5.5, None),  # 10
    (39.703, 3.0, (1.80518, 25.5)),
    (69.777, 45.122, None),
    (70, 3.0, (1.62041, 60.3)),
    (-86.56, 0.1, None),
    (41.61, 5.0, (1.64, 60.2)),  # 15
    (-54, 0.9, (1.80518, 25.5)),
    (876.482, 1.194, None),
    (0.0, 3.0, None),  # 18: stop
    (-64.08, 1.0, (1.6968, 55.6)),
    (24.08, 5.8, (1.71736, 29.5)),  # 20
    (38.585, 5.0, None),
    (-122.5, 5.0, (1.8061, 41)),
    (-38.25, 4.2, None),
    (0.0, 8.0, (1.755, 52.4)),
    (-23.77, 1.5, (1.7552, 27.5)),  # 25
    (-83.107, 48.4828, None),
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
