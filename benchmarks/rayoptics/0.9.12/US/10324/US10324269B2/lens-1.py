"""US10324269B2/lens-1: microscope objective, 14 elements, 3 mm, NA 1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9

ROWS = [  # radius (0 is flat), thickness, index
    (7.3475, 2.719, 1.7847),  # 1
    (11.08, 4.361, 1.7725),
    (3.3463, 4.272, None),
    (-3.7146, 0.578, 1.63775),
    (12.7768, 5.386, 1.43875),  # 5
    (-6.3796, 0.15, None),
    (24.5259, 5.141, 1.43875),
    (-12.2183, 0.25, None),
    (32.0204, 0.564, 1.63775),
    (7.8092, 7.275, 1.43875),  # 10
    (-14.4615, 0.565, 1.63775),
    (-45.4925, 0.311, None),
    (10.2544, 3.659, 1.43875),
    (28.0828, 0.573, 1.738),
    (8.042, 7.376, 1.43875),  # 15
    (-13.0236, 0.15, None),
    (7.6719, 1.306, 1.883),
    (10.0, 0.1, None),
    (3.3067, 3.649, 1.883),
    (3.0323, 0.756, 1.51633),  # 20
    (0.0, 0.152, 1.51495),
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
out["fg1"] = float(build(ROWS[16:20]).fl_obj)
out["fg2"] = float(build(ROWS[6:16]).fl_obj)
out["fg3"] = float(build(ROWS[0:6]).fl_obj)
print(json.dumps(out))
