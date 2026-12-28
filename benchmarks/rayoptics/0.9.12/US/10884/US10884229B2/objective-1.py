"""US10884229B2/objective-1: microscope objective, 15 elements, 3 mm, NA 1.407. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.442

ROWS = [  # radius (0 is flat), thickness, index
    (7.7389, 4.0191, 1.738),  # 1
    (88.9884, 2.0575, None),
    (-19.7083, 0.6719, 1.7725),
    (4.2921, 2.7299, None),
    (-3.2192, 3.0573, 1.83481),  # 5
    (-27.2052, 3.3233, 1.56907),
    (-6.327, 0.15, None),
    (477.429, 2.6476, 1.56907),
    (-11.447, 0.15, None),
    (75.6786, 0.5, 1.61336),  # 10
    (7.6348, 7.079, 1.43875),
    (-9.7119, 0.5, 1.63775),
    (-43.1492, 0.15, None),
    (11.9231, 5.7586, 1.43875),
    (-15.7885, 0.5, 1.63775),  # 15
    (11.1433, 4.6001, 1.43875),
    (-47.7023, 0.15, None),
    (25.852, 3.5431, 1.56907),
    (-21.4823, 0.15, None),
    (13.4193, 1.7004, 1.56907),  # 20
    (31.7782, 0.15, None),
    (3.9835, 5.1423, 1.83481),
    (1.3539, 0.5525, 1.51633),
    (0.0, 0.1804, 1.51495),
    (0.0, 0.17, 1.52397),  # 25
    (0.0, -0.00828, None),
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
