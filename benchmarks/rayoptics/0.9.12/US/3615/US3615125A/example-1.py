"""US3615125A/example-1: zoom lens, 15 elements, 80 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 80 / 4.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (123.951, 5.0, (1.62041, 60.3)),  # 1
    (-381.17, 0.1, None),
    (135.63, 7.3, (1.61375, 56.3)),
    (-156, 2.0, (1.7552, 27.5)),
    (357.629, 1.33, None),  # 5
    (10000, 3.7, (1.68893, 31.1)),
    (-44.55, 1.0, (1.51728, 69.6)),
    (49.824, 4.4, None),
    (-45.25, 1.2, (1.62041, 60.3)),
    (149.585, 39.4, None),  # 10
    (121.5, 4.0, (1.62041, 60.3)),
    (-51.315, 1.0, (1.62004, 36.3)),
    (-148.009, 10.88, None),
    (80.803, 4.7, (1.54814, 45.9)),
    (-1347.294, 0.7, None),  # 15
    (32.6, 10.4, (1.53172, 48.9)),
    (-222.2, 2.8, (1.7847, 26.1)),
    (44.818, 3.0, None),
    (0.0, 35.1, None),  # 19: stop
    (103.461, 3.8, (1.5168, 64.2)),  # 20
    (-63.36, 3.0, None),
    (-31.22, 1.5, (1.744, 44.9)),
    (40, 4.9, (1.69895, 30)),
    (0.0, 0.1, None),
    (62.328, 4.0, (1.70154, 41.1)),  # 25
    (-2085.243, 40.0, None),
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
