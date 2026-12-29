"""US4447137A/example-1: telephoto lens, 7 elements, 135 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 135 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (64.573, 11.45, (1.618, 63.4)),  # 1
    (3710.762, 0.1, None),
    (50.679, 4.05, (1.7495, 35.3)),
    (38.886, 10.07, (1.72916, 54.7)),
    (94.734, 3.68, None),  # 5
    (383.622, 10.16, (1.68893, 31.1)),
    (29.564, 22.43537, None),
    (0.0, 4.29463, None),  # 8: stop
    (-41.519, 3.55, (1.80518, 25.4)),
    (-41.5, 16.7, None),  # 10
    (70.634, 4.05, (1.7, 48.1)),
    (119.936, 4.05, None),
    (250.369, 3.54, (1.7, 48.1)),
    (1996.195, 40.9839, None),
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
