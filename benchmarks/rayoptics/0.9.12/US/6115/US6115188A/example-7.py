"""US6115188A/example-7: telephoto lens, 15 elements, 392.63 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 392.63 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (230.594, 19.5, (1.496999, 81.6)),  # 1
    (-485.236, 25.0, None),
    (116.456, 18.5, (1.496999, 81.6)),
    (16559.44, 3.16, None),
    (-598.951, 5.0, (1.834807, 42.7)),  # 5
    (180.809, 5.0, None),
    (101.603, 18.0, (1.43387, 95.1)),
    (-1247.77, 0.3, None),
    (61.716, 8.0, (1.51633, 64.2)),
    (49.261, 32.01, None),  # 10
    (554.747, 5.5, (1.805181, 25.4)),
    (-143.642, 3.2, (1.882997, 40.8)),
    (113.429, 80.43, None),
    (0.0, 3.0, None),  # 14: stop
    (147.302, 2.0, (1.846658, 23.9)),  # 15
    (48.444, 7.5, (1.772499, 49.6)),
    (-261.799, 2.5, None),
    (94.352, 4.8, (1.846659, 23.8)),
    (-180.338, 2.0, (1.696797, 55.5)),
    (37.593, 7.0, None),  # 20
    (-125.641, 2.0, (1.772499, 49.6)),
    (90.522, 3.0, None),
    (71.238, 7.0, (1.48749, 70.2)),
    (-100, 0.3, None),
    (56.853, 5.5, (1.804, 46.6)),  # 25
    (2177.114, 0.98, None),
    (-288.865, 2.5, (1.882997, 40.8)),
    (127.69, 10.0, None),
    (0.0, 10.0, None),
    (0.0, 2.0, (1.51633, 64.2)),  # 30
    (0.0, 52.9099, None),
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
