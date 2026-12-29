"""US4923292A/example-1: camera lens, 8 elements, 49.97 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 49.97 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (64.495, 1.65, (1.51633, 64.1)),  # 1
    (24.144, 14.08, None),
    (22.308, 4.16, (1.58313, 59.4)),
    (2539.384, 0.1, None),
    (14.753, 3.06, (1.69895, 30.1)),  # 5
    (12.304, 8.462272, None),
    (0.0, 6.087728, None),  # 7: stop
    (-15.364, 1.3, (1.80518, 25.4)),
    (308.065, 0.52, None),
    (-121.136, 4.28, (1.72, 46)),  # 10
    (-19.091, 0.46, None),
    (57.74, 3.42, (1.8061, 40.9)),
    (-69.466, 1.0, None),
    (121.956, 1.3, (1.7495, 35.3)),
    (40.95, 5.69, None),  # 15
    (220.799, 2.64, (1.74077, 27.8)),
    (-121.188, 37.9016, None),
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
