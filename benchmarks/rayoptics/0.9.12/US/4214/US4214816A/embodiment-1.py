"""US4214816A/embodiment-1: telephoto lens, 5 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 100 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (40.68, 5.2, (1.6073, 59.5)),  # 1
    (453.8, 0.23, None),
    (33.59, 5.2, (1.67, 57.1)),
    (79.52, 1.7, None),
    (188.42, 4.3, (1.6727, 32.2)),  # 5
    (103, 2.8, None),
    (113.9, 5.5, (1.7552, 27.5)),
    (20.18, 6.522, None),
    (0.0, 17.778, None),  # 9: stop
    (65.15, 1.8, (1.8052, 25.4)),  # 10
    (211.9, 41.2474, None),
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
