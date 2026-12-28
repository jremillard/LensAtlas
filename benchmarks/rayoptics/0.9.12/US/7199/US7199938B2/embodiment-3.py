"""US7199938B2/embodiment-3: microscope objective, 15 elements, 3 mm, NA 1.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.88

ROWS = [  # radius (0 is flat), thickness, index
    (11.2491, 2.8326, 1.738),  # 1
    (-13.7835, 2.79, 1.603),
    (4.7658, 4.095, None),
    (-8.9722, 1.0, 1.61336),
    (101.6701, 5.1442, 1.43875),  # 5
    (-9.0969, 0.2, None),
    (18.7213, 3.2446, 1.43875),
    (-12.6163, 1.1, 1.673),
    (0.0, 0.2, None),
    (24.7148, 5.9316, 1.43875),  # 10
    (-7.1356, 1.0, 1.63775),
    (-18.379, 0.3, None),
    (46.6847, 3.1351, 1.43875),
    (-12.3589, 1.0, 1.673),
    (14.8866, 6.3968, 1.43875),  # 15
    (-10.853, 0.1, None),
    (21.9219, 4.2475, 1.43875),
    (-31.2166, 0.2, None),
    (7.3349, 1.9, 1.56907),
    (14.6318, 0.14, None),  # 20
    (2.8215, 3.13, 1.7725),
    (3.0558, 0.7, 1.51633),
    (0.0, 0.15, 1.51548),
    (0.0, 0.17, 1.521),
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
out["bf"] = float(lens.bfl)
out["fg1"] = float(build(ROWS[20:22]).fl_obj)
out["fg2"] = float(build(ROWS[16:20]).fl_obj)
out["fg3"] = float(build(ROWS[6:16]).fl_obj)
out["fg4"] = float(build(ROWS[3:6]).fl_obj)
out["fg5"] = float(build(ROWS[0:3]).fl_obj)
print(json.dumps(out))
