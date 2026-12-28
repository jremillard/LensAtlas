"""US11402619B2/objective-1: microscope objective, 15 elements, 2.987 mm, NA 1.403. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 8.38152

ROWS = [  # radius (0 is flat), thickness, index
    (7.4941, 3.9456, 1.7434),  # 1
    (317.4945, 1.9038, None),
    (-14.2972, 0.6596, 1.77621),
    (4.2529, 2.4336, None),
    (-3.2797, 3.2378, 1.83945),  # 5
    (-31.7183, 3.342, 1.57098),
    (-6.2229, 0.15, None),
    (101.2901, 2.4741, 1.57098),
    (-12.6033, 0.15, None),
    (81.3837, 0.5, 1.64132),  # 10
    (8.1587, 6.6916, 1.43986),
    (-9.1821, 0.5, 1.64132),
    (-40.0585, 0.15, None),
    (11.6353, 5.8504, 1.43986),
    (-24.2989, 0.5, 1.64132),  # 15
    (9.6779, 5.1443, 1.43986),
    (-76.4362, 0.15, None),
    (41.8367, 3.945, 1.57098),
    (-19.1349, 0.15, None),
    (10.6109, 1.9283, 1.57098),  # 20
    (28.648, 0.15, None),
    (3.6916, 4.7638, 1.80811),
    (1.3126, 0.55, 1.51825),
    (0.0, 0.18, 1.51793),
    (0.0, 0.17, 1.52626),  # 25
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
