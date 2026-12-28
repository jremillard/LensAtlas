"""US4621909A/embodiment-1: camera lens, 7 elements, 51.6 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 51.6 / 1.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (41.885, 4.8, (1.79668, 45.5)),  # 1
    (323.526, 0.1, None),
    (27.794, 5.0, (1.79631, 41)),
    (41.731, 1.7, None),
    (86.627, 1.6, (1.69895, 30.1)),  # 5
    (18.136, 8.0, None),
    (0.0, 7.195, None),  # 7: stop
    (-17.038, 1.0, (1.72825, 28.3)),
    (-400, 7.0, (1.79668, 45.5)),
    (-27.275, 0.2, None),  # 10
    (-105.064, 4.4, (1.713, 54)),
    (-31.505, 0.916, None),
    (125, 2.8, (1.77279, 49.4)),
    (-210.375, 38.1187, None),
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
