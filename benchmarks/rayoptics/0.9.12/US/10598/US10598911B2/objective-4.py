"""US10598911B2/objective-4: microscope objective, 15 elements, 4.504 mm, NA 1.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 12.431

ROWS = [  # radius (0 is flat), thickness, index
    (9.52, 1.691, 1.84666),  # 1
    (13.348, 0.15, None),
    (8.595, 1.42, 1.72916),
    (11.142, 0.748, None),
    (11.442, 3.119, 1.883),  # 5
    (4.2567, 4.233, None),
    (-4.4581, 1.0, 1.63775),
    (18.2659, 5.372, 1.56907),
    (-7.1635, 0.15, None),
    (50.5554, 4.314, 1.43875),  # 10
    (-8.5254, 0.7, 1.63775),
    (21.3625, 3.762, 1.43875),
    (-18.4334, 0.2, None),
    (15.7804, 5.284, 1.56907),
    (-21.5942, 0.8, 1.673),  # 15
    (12.0683, 5.875, 1.43875),
    (-20.6252, 0.15, None),
    (12.1444, 3.75, 1.56907),
    (2928.3365, 0.15, None),
    (4.9331, 2.935, 1.883),  # 20
    (5.7317, 0.15, None),
    (3.9162, 2.631, 1.883),
    (1.02, 0.6, 1.51633),
    (0.0, 0.157, 1.51495),
    (0.0, 0.17, 1.52397),  # 25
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
