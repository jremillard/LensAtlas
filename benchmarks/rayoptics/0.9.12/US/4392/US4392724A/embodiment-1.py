"""US4392724A/embodiment-1: telephoto lens, 10 elements, 105 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 105 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (74.5, 5.0, (1.77279, 49.4)),  # 1
    (-1042.7, 0.15, None),
    (29, 5.0, (1.717, 48.1)),
    (57, 2.0, None),
    (91.28, 2.0, (1.7495, 35.2)),  # 5
    (24.131, 13.9866, None),
    (-31.19, 2.0, (1.68893, 31.1)),
    (300, 10.5, (1.7335, 51.1)),
    (-41.983, 1.5, None),
    (0.0, 1.5, None),  # 10: stop
    (310.3, 5.0, (1.6935, 53.8)),
    (-70.248, 8.1258, None),
    (-191.637, 4.0, (1.59507, 35.5)),
    (-55.637, 2.0, None),
    (-114.216, 1.8, (1.79668, 45.5)),  # 15
    (50.88, 1.8, None),
    (45.69, 6.0, (1.59507, 35.5)),
    (-175.85, 4.6, None),
    (-38.545, 2.0, (1.80454, 39.6)),
    (-77.213, 43.1068, None),  # 20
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
