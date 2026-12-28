"""US12535649B2/objective-2: microscope objective, 13 elements, 3.6 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.76

ROWS = [  # radius (0 is flat), thickness, index
    (14.385, 2.194, 1.7888),  # 1
    (-7.2372, 1.191, 1.48749),
    (4.5205, 2.585, None),
    (-2.8933, 2.57, 1.65412),
    (105.9012, 4.804, 1.56907),  # 5
    (-6.0577, 0.2, None),
    (93.6689, 5.015, 1.43875),
    (-6.285, 0.692, 1.6134),
    (10.3822, 4.284, 1.43875),
    (-20.2765, 0.25, None),  # 10
    (12.1339, 6.128, 1.43875),
    (-14.1151, 2.616, 1.65412),
    (-42.9739, 0.2, None),
    (21.2762, 1.587, 1.6134),
    (7.8854, 5.456, 1.43875),  # 15
    (-39.2527, 0.15, None),
    (10.033, 2.23, 1.56907),
    (28.3283, 0.2, None),
    (5.5903, 2.306, 1.883),
    (9.4059, 4.04, None),  # 20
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
out["fg1"] = float(build(ROWS[10:20]).fl_obj)
out["fg2"] = float(build(ROWS[0:10]).fl_obj)
print(json.dumps(out))
