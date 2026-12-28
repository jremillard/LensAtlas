"""US11016281B2/table-5: microscope system, 19 elements, NA 1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 7.375
OBJECT_DISTANCE = 156.927

ROWS = [  # radius (0 is flat), thickness, index
    (-40.6619, 3.03, 1.64825),  # 1
    (50.71, 6.024, 1.83932),
    (-84.3099, 0.697, None),
    (102.8477, 3.474, 1.81077),
    (37.5679, 7.732, 1.48915),  # 5
    (-68.7541, 119.0, None),
    (7.7872, 4.056, 1.74341),
    (160.5239, 2.0396, None),
    (-15.9215, 0.5, 1.77621),
    (4.4975, 2.7792, None),  # 10
    (-3.3871, 3.016, 1.83945),
    (-21.2446, 3.339, 1.57098),
    (-6.2225, 0.15, None),
    (-96.6908, 2.165, 1.57098),
    (-11.8705, 0.15, None),  # 15
    (71.7589, 0.5, 1.61664),
    (7.4439, 7.02, 1.43986),
    (-8.9209, 0.5, 1.64132),
    (-38.1374, 0.15, None),
    (12.8588, 5.162, 1.43986),  # 20
    (-16.5897, 0.5, 1.64132),
    (11.9163, 5.046, 1.43986),
    (-31.1937, 0.15, None),
    (25.3193, 3.895, 1.43986),
    (-18.406, 0.15, None),  # 25
    (14.9285, 1.963, 1.57098),
    (78.3319, 0.15, None),
    (4.1166, 5.348, 1.83945),
    (1.319, 0.54, 1.51825),
    (0.0, 0.18, 1.51793),  # 30
    (0.0, 0.17, 1.52626),
    (0.0, 0.0001, None),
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


lens = build(ROWS, OBJECT_DISTANCE)
out = {}
out["m"] = abs(float(lens.m))
print(json.dumps(out))
