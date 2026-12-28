"""US4447137A/example-2: telephoto lens, 7 elements, 135 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 135 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (71.398, 12.9, (1.62041, 60.3)),  # 1
    (4020.868, 0.1, None),
    (52.33, 4.82, (1.72342, 37.9)),
    (31.309, 15.0, (1.6968, 55.5)),
    (94.161, 4.05, None),  # 5
    (461.054, 8.17, (1.6727, 32.1)),
    (30.267, 17.19, None),
    (0.0, 17.19, None),  # 8: stop
    (-41.362, 4.37, (1.70154, 41.2)),
    (-40.027, 6.87, None),  # 10
    (71.985, 4.05, (1.72, 46)),
    (143.722, 4.0, None),
    (248.646, 4.0, (1.7, 48.1)),
    (1506.638, 40.7543, None),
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
