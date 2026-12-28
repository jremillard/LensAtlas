"""US11199687B2/objective-2: microscope objective, 10 elements, 8.997 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 14.3952

ROWS = [  # radius (0 is flat), thickness, index
    (10.6176, 3.2224, 1.74341),  # 1
    (18.2915, 0.1893, None),
    (10.8089, 2.4852, 1.59143),
    (6.0703, 5.0, None),
    (-8.3092, 1.5, 1.64132),  # 5
    (16.29, 4.7937, 1.43985),
    (-11.4105, 0.244, None),
    (15.4042, 5.1873, 1.43985),
    (-13.9146, 1.5, 1.64132),
    (13.3141, 6.4511, 1.43985),  # 10
    (-16.1689, 4.5623, None),
    (18.3726, 4.1552, 1.43985),
    (-30.0054, 0.2485, None),
    (6.7957, 3.5581, 1.49846),
    (10.4984, 0.2483, None),  # 15
    (5.0543, 4.6762, 1.57098),
    (3.1129, 1.17, None),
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
out["fg1"] = float(build(ROWS[13:17]).fl_obj)
out["fg2"] = float(build(ROWS[7:13]).fl_obj)
out["fg3"] = float(build(ROWS[0:7]).fl_obj)
print(json.dumps(out))
