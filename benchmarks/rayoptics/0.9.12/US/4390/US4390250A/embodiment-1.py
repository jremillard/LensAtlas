"""US4390250A/embodiment-1: camera lens, 6 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 100 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.354, 8.48, (1.7725, 49.66)),  # 1
    (72.216, 3.81, None),
    (-219.771, 2.93, (1.84666, 23.9)),
    (88.278, 5.81, None),
    (62.729, 5.87, (1.72, 43.7)),  # 5
    (-159.925, 3.28, None),
    (0.0, 3.29, None),  # 7: stop
    (-154.973, 5.87, (1.74, 28.29)),
    (-208.075, 11.53, None),
    (-19.275, 3.52, (1.68893, 31.08)),  # 10
    (-40.914, 2.85, None),
    (-156.17, 10.27, (1.80518, 25.43)),
    (-70.171, 33.9384, None),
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
