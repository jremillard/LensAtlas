"""US4786152A/embodiment-2: telephoto lens, 8 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 100 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (36.354, 5.665, (1.4931, 83.55)),  # 1: stop
    (-393.742, 0.152, None),
    (40.866, 5.67, (1.5168, 64.2)),
    (73.223, 0.169, None),
    (26.82, 4.091, (1.58913, 61.11)),  # 5
    (84.56, 0.928, None),
    (416.813, 2.681, (1.62588, 35.7)),
    (18.326, 14.168, None),
    (2276.659, 2.108, (1.75, 25.14)),
    (-79.897, 1.546, (1.6405, 60.08)),  # 10
    (48.627, 3.544, None),
    (55.161, 1.035, (1.56732, 42.84)),
    (27.732, 18.134, None),
    (41.398, 4.096, (1.48749, 70.44)),
    (-68.776, 31.4853, None),  # 15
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
