"""US8773783B2/example-2: camera lens, 10 elements, 83.3 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 83.3 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (102.902, 2.53, (1.84666, 23.8)),  # 1
    (163.192, 0.15, None),
    (43.649, 5.86, (1.5924, 68.3)),
    (122.954, 1.73, None),
    (40.248, 9.19, (1.72916, 54.7)),  # 5
    (94.917, 1.3, (1.69591, 17.7)),
    (262.229, 2.7, (1.80518, 25.4)),
    (25.845, 8.06, None),
    (0.0, 20.75, None),  # 9: stop
    (-28.746, 2.4, (1.72825, 28.5)),  # 10
    (-137.398, 1.08, None),
    (-63.671, 8.56, (1.883, 40.8)),
    (-36.024, 0.15, None),
    (96.577, 4.6, (1.7725, 49.6)),
    (-115.161, 1.5, None),  # 15
    (-135.342, 1.9, (1.62588, 35.7)),
    (70.73, 4.54, (1.883, 40.8)),
    (-389.95, 39.11, None),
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
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
