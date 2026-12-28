"""US11002950B2/objective-3: microscope objective, 15 elements, 45 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 36

ROWS = [  # radius (0 is flat), thickness, index
    (50.0023, 6.2995, 1.75504),  # 1
    (-294.7101, 2.0, 1.63779),
    (33.833, 1.9344, None),
    (47.6049, 3.9049, 1.75504),
    (228.7538, 2.0, 1.63779),  # 5
    (94.7933, 0.1, None),
    (49.9894, 16.6885, 1.73806),
    (-77.2046, 7.1061, 1.61344),
    (20.7265, 4.8884, None),
    (-32.3362, 12.0, 1.43876),  # 10
    (-20.616, 0.8, 1.63779),
    (38.5172, 10.4675, 1.43876),
    (-46.0232, 0.1, None),
    (62.1359, 12.8018, 1.63779),
    (66.4218, 13.4741, 1.43876),  # 15
    (-44.818, 0.1, None),
    (55.2747, 4.0, 1.51635),
    (25.3911, 15.7484, 1.43876),
    (-90.581, 0.1, None),
    (42.3993, 7.0, 1.60303),  # 20
    (144.2477, 0.1, None),
    (41.033, 18.2948, 1.75504),
    (21.4448, 9.9046, None),
    (0.0, 0.187, 1.52103),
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
print(json.dumps(out))
