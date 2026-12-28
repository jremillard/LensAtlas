"""US10324269B2/objective-2: microscope objective, 14 elements, 3 mm, NA 1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9

ROWS = [  # radius (0 is flat), thickness, index
    (7.3961, 2.536, 1.80518),  # 1
    (12.0, 0.5, None),
    (10.3549, 3.461, 1.7725),
    (3.4655, 4.37, None),
    (-3.8526, 0.597, 1.63775),  # 5
    (13.6512, 5.523, 1.43875),
    (-6.4418, 0.15, None),
    (34.4139, 4.759, 1.43875),
    (-12.1423, 0.25, None),
    (48.0863, 0.475, 1.63775),  # 10
    (8.2794, 6.542, 1.43875),
    (-14.1108, 0.523, 1.63775),
    (-45.2348, 0.283, None),
    (10.1926, 4.357, 1.43875),
    (75.5769, 0.523, 1.738),  # 15
    (8.042, 7.37, 1.43875),
    (-12.6465, 0.15, None),
    (7.2578, 1.597, 1.883),
    (10.0, 0.1, None),
    (3.4989, 4.088, 1.883),  # 20
    (2.9657, 0.6, 1.51633),
    (0.0, 0.143, 1.51495),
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
