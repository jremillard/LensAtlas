"""US6115188A/example-10: telephoto lens, 14 elements, 490.93 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 490.93 / 4.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (242.495, 19.0, (1.496999, 81.6)),  # 1
    (-351.283, 0.15, None),
    (159.444, 15.0, (1.43387, 95.1)),
    (31432.35, 3.17, None),
    (-516.52, 6.0, (1.834807, 42.7)),  # 5
    (301.745, 30.45, None),
    (132.657, 14.0, (1.496999, 81.6)),
    (8379.413, 22.08, None),
    (75.972, 8.0, (1.48749, 70.2)),
    (59.171, 22.8, None),  # 10
    (13718.51, 5.0, (1.846659, 23.8)),
    (-203.722, 3.5, (1.772499, 49.6)),
    (130.311, 78.5, None),
    (0.0, 5.0, None),  # 14: stop
    (137.869, 2.0, (1.805177, 25.4)),  # 15
    (42.021, 7.5, (1.712995, 53.8)),
    (-389.647, 1.5, None),
    (94.344, 4.5, (1.846659, 23.8)),
    (-358.808, 2.0, (1.58913, 61.2)),
    (40.774, 6.0, None),  # 20
    (-119.482, 2.0, (1.882997, 40.8)),
    (122.392, 7.46, None),
    (112.383, 5.0, (1.48749, 70.2)),
    (-244.999, 5.0, None),
    (84.638, 5.0, (1.581439, 40.8)),  # 25
    (826.832, 10.0, None),
    (0.0, 30.0, None),
    (0.0, 2.0, (1.51633, 64.2)),
    (0.0, 86.5706, None),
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
