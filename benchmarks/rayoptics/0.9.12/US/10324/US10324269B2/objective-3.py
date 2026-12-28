"""US10324269B2/objective-3: microscope objective, 15 elements, 3 mm, NA 1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9

ROWS = [  # radius (0 is flat), thickness, index
    (7.1561, 2.737, 1.7847),  # 1
    (9.9919, 4.346, 1.7725),
    (3.1086, 4.018, None),
    (-4.175, 0.57, 1.63775),
    (10.4018, 5.038, 1.43875),  # 5
    (-7.0141, 0.15, None),
    (35.9049, 5.468, 1.43875),
    (-10.3799, 0.249, None),
    (27.1528, 0.485, 1.63775),
    (8.6066, 7.533, 1.43875),  # 10
    (-11.4502, 0.502, 1.63775),
    (-36.573, 0.366, None),
    (10.5162, 3.517, 1.43875),
    (30.4208, 0.474, 1.738),
    (8.042, 6.797, 1.43875),  # 15
    (-16.1699, 0.15, None),
    (132.2999, 1.2, 1.883),
    (-49.7862, 0.15, None),
    (8.8357, 0.924, 1.883),
    (10.0, 0.1, None),  # 20
    (3.2561, 3.705, 1.883),
    (2.8462, 0.667, 1.51633),
    (0.0, 0.144, 1.51495),
    (0.0, 0.17, 1.52397),
    (0.0, 0.0, None),  # 25
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
out["fg1"] = float(build(ROWS[16:22]).fl_obj)
out["fg2"] = float(build(ROWS[6:16]).fl_obj)
out["fg3"] = float(build(ROWS[0:6]).fl_obj)
print(json.dumps(out))
