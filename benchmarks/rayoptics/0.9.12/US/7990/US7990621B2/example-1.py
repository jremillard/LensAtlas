"""US7990621B2/example-1: projection lens, 14 elements, 1 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.834, 0.673, (1.713, 53.9)),  # 1
    (11.954, 0.009, None),
    (2.822, 0.149, (1.713, 53.9)),
    (1.63, 0.517, None),
    (4.781, 0.117, (1.497, 81.5)),  # 5
    (1.704, 0.567, None),
    (-4.245, 0.097, (1.8467, 23.8)),
    (2.207, 1.628, None),
    (8.895, 0.554, (1.5168, 64.2)),
    (-2.528, 0.602, None),  # 10
    (9.008, 0.09, (1.5891, 61.1)),
    (1.999, 0.123, None),
    (3.42, 0.316, (1.699, 30.1)),
    (-7.991, 0.864, None),
    (0.0, 1.462, None),  # 15: stop
    (-29.214, 0.183, (1.6034, 38)),
    (-2.001, 0.361, None),
    (-3.385, 0.099, (1.5688, 56.4)),
    (2.169, 0.095, None),
    (31.403, 0.426, (1.5174, 52.4)),  # 20
    (-0.914, 0.079, (1.8467, 23.8)),
    (-2.302, 0.728, None),
    (0.0, 0.404, (1.4875, 70.2)),
    (-1.835, 0.009, None),
    (4.148, 0.532, (1.497, 81.5)),  # 25
    (-2.015, 0.095, (1.834, 37.2)),
    (-3.554, 0.815, None),
    (0.0, 2.134, (1.5163, 64.1)),
    (0.0, -0.0047, None),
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
