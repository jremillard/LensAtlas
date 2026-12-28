"""US7239455B2/example-1: telephoto lens, 9 elements, 291.95 mm, f/4.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 291.95 / 4.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (76.668, 8.94, (1.70154, 41.1)),  # 1
    (154.99, 13.27, None),
    (127.54, 2.9, (1.8061, 33.3)),
    (48.901, 0.48, None),
    (48.803, 16.36, (1.43875, 95)),  # 5
    (-1650.8, 0.25, None),
    (81.457, 30.0, (1.62041, 60.4)),
    (227.58, 5.55, None),
    (1463.5, 4.2, (1.80518, 25.5)),
    (-88.987, 2.8, (1.744, 44.8)),  # 10
    (69.551, 32.87, None),
    (0.0, 37.08, None),  # 12: stop
    (147.6, 3.0, (1.7432, 49.3)),
    (59.167, 16.37, None),
    (73.26, 2.1, (1.80518, 25.5)),  # 15
    (42.11, 8.54, (1.8061, 33.3)),
    (205.07, 70.1765, None),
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
