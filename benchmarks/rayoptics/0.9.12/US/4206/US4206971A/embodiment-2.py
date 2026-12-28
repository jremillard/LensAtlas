"""US4206971A/embodiment-2: camera lens, 5 elements, -125.403 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = -125.403 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (121.015, 4.0, (1.59507, 35.6)),  # 1: stop
    (-100.184, 2.008, None),
    (-118.42, 1.8, (1.79668, 45.4)),
    (35.5, 1.8, None),
    (36.8, 6.0, (1.59507, 35.6)),  # 5
    (-5196.816, 4.575, None),
    (-99.964, 1.5, (1.79668, 45.4)),
    (70.033, 0.2, None),
    (53.938, 9.0, (1.51009, 63.4)),
    (-180.939, -135.4461, None),  # 10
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
