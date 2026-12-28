"""US10884229B2/objective-3: microscope objective, 17 elements, 1.802 mm, NA 1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.2258

ROWS = [  # radius (0 is flat), thickness, index
    (5.8878, 4.3375, 1.738),  # 1
    (22.079, 1.0, 1.51633),
    (5.4713, 1.1, None),
    (-16.1481, 1.0, 1.755),
    (3.3075, 1.7, None),  # 5
    (-2.3315, 1.0, 1.63775),
    (10.1104, 5.3476, 1.56907),
    (-5.1902, 0.15, None),
    (28.8995, 1.0, 1.755),
    (8.0374, 3.7776, 1.43875),  # 10
    (-12.8304, 0.15, None),
    (13.8019, 1.1, 1.755),
    (6.7513, 4.9349, 1.43875),
    (-12.9929, 1.2, 1.755),
    (-38.3223, 0.15, None),  # 15
    (10.2507, 4.9604, 1.43875),
    (-12.289, 1.3, 1.63775),
    (9.3615, 5.5296, 1.43875),
    (-12.0693, 0.15, None),
    (34.6539, 2.0636, 1.43875),  # 20
    (-26.7162, 0.15, None),
    (15.1633, 2.7388, 1.56907),
    (-57.0411, 0.15, None),
    (2.758, 3.2449, 1.804),
    (2.5256, 0.4895, 1.51633),  # 25
    (0.0, 0.1502, 1.51495),
    (0.0, 0.17, 1.52397),
    (0.0, 0.0, None),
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
