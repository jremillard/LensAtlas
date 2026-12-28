"""US4666260A/example-1: telephoto lens, 10 elements, 200 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 200 / 4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (100.7, 4.5, (1.48749, 70.1)),  # 1
    (214.834, 0.5, None),
    (56.079, 9.96, (1.497, 81.6)),
    (-2002.939, 0.5, None),
    (42.778, 7.32, (1.497, 81.6)),  # 5
    (100.598, 2.82, None),
    (181.169, 2.8, (1.6134, 43.8)),
    (31.143, 12.41, None),
    (-59.122, 2.5, (1.61293, 37)),
    (-389.821, 3.68, (1.6968, 55.5)),  # 10
    (-98.827, 0.2, None),
    (147.652, 4.59, (1.734, 51.5)),
    (-226.517, 4.8, None),
    (0.0, 2.73, None),  # 14: stop
    (-167.918, 2.5, (1.80518, 25.4)),  # 15
    (-77.836, 0.7, None),
    (-95.674, 5.5, (1.713, 53.8)),
    (54.994, 39.83, None),
    (95.94, 4.3, (1.51633, 64.1)),
    (-321.938, 76.8665, None),  # 20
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
