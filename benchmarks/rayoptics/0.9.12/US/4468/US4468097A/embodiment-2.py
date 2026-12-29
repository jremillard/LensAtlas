"""US4468097A/embodiment-2: camera lens, 15 elements, 80 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 80 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (164, 2.7, (1.7552, 27.6)),  # 1
    (105.11, 10.5, (1.50032, 82.3)),
    (-425.427, 0.2, None),
    (160, 5.0, (1.50032, 82.3)),
    (405.897, 4.2245, None),  # 5
    (-300, 1.6, (1.78797, 47.5)),
    (80.9, 9.0, (1.7552, 27.6)),
    (-66.99, 1.45, (1.58144, 40.8)),
    (90, 6.6, None),
    (-80, 1.8, (1.58913, 61.2)),  # 10
    (346.871, 50.425, None),
    (200, 7.0, (1.67025, 57.6)),
    (-65, 1.45, (1.80518, 25.4)),
    (-149.342, 22.928, None),
    (0.0, 2.39, None),  # 15: stop
    (41.2, 6.0, (1.78797, 47.5)),
    (158.55, 6.0, None),
    (-206.77, 4.5, (1.78797, 47.5)),
    (-80.9, 1.5, None),
    (-78.547, 2.0, (1.7552, 27.6)),  # 20
    (147.06, 19.0, None),
    (260, 3.5, (1.63854, 55.5)),
    (-299.3, 22.7, None),
    (-24.38, 3.0, (1.713, 54)),
    (-48.971, 0.2, None),  # 25
    (77, 4.5, (1.61293, 37)),
    (-295.287, 40.639, None),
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
