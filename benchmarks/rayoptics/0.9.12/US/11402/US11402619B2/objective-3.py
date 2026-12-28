"""US11402619B2/objective-3: microscope objective, 15 elements, 2.999 mm, NA 1.415. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 8.48717

ROWS = [  # radius (0 is flat), thickness, index
    (7.8414, 3.8411, 1.7434),  # 1
    (145.3293, 2.01, None),
    (-18.4288, 0.9358, 1.77621),
    (4.4146, 2.8479, None),
    (-3.3607, 3.1274, 1.83945),  # 5
    (-23.4041, 3.2831, 1.57098),
    (-6.4903, 0.15, None),
    (-183.18, 2.6566, 1.57098),
    (-11.2219, 0.15, None),
    (64.1462, 0.5, 1.64132),  # 10
    (7.69, 6.9499, 1.43986),
    (-9.6567, 0.5, 1.64132),
    (-35.8722, 0.15, None),
    (12.2707, 5.8461, 1.43986),
    (-14.7222, 0.5, 1.64132),  # 15
    (11.834, 4.5709, 1.43986),
    (-40.7795, 0.15, None),
    (32.2528, 3.3455, 1.57098),
    (-19.5814, 0.15, None),
    (14.5548, 1.6998, 1.57098),  # 20
    (40.9917, 0.15, None),
    (4.0219, 5.2034, 1.83945),
    (1.288, 0.5525, 1.51825),
    (0.0, 0.1801, 1.51793),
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
