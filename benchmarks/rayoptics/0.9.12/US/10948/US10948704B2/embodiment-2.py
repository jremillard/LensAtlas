"""US10948704B2/embodiment-2: microscope objective, 10 elements, 9 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 14.4

ROWS = [  # radius (0 is flat), thickness, index
    (11.4968, 3.049, 1.74341),  # 1
    (20.9997, 0.731, None),
    (10.7265, 2.646, 1.74435),
    (6.3912, 5.0, None),
    (-8.2723, 1.5, 1.64132),  # 5
    (18.5, 4.943, 1.43986),
    (-10.8229, 0.497, None),
    (15.1109, 5.289, 1.43986),
    (-12.5928, 1.5, 1.64132),
    (13.3079, 7.051, 1.43986),  # 10
    (-18.2379, 2.218, None),
    (18.1688, 3.701, 1.43986),
    (-30.0778, 0.296, None),
    (7.3726, 3.921, 1.43986),
    (8.3753, 0.278, None),  # 15
    (5.5638, 5.316, 1.77621),
    (4.0367, 1.22, None),
    (0.0, 0.17, 1.52626),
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
out["fg1"] = float(build(ROWS[4:17]).fl_obj)
out["fg2"] = float(build(ROWS[0:4]).fl_obj)
print(json.dumps(out))
