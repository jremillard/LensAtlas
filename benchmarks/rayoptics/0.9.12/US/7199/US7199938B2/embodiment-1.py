"""US7199938B2/embodiment-1: microscope objective, 14 elements, 3 mm, NA 1.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.88

ROWS = [  # radius (0 is flat), thickness, index
    (13.3762, 3.2178, 1.71736),  # 1
    (-14.9668, 5.1425, 1.603),
    (5.2804, 4.6044, None),
    (-5.7707, 1.0, 1.673),
    (9.5374, 4.7832, 1.603),  # 5
    (-9.2626, 0.6, None),
    (28.1567, 3.1803, 1.43875),
    (-15.5341, 0.2, None),
    (29.9163, 1.0, 1.7725),
    (7.3922, 5.7718, 1.43875),  # 10
    (-12.9696, 1.0, 1.61336),
    (-21.2722, 0.2, None),
    (8.8207, 5.4885, 1.43875),
    (-21.2676, 1.0, 1.738),
    (7.0761, 5.9531, 1.497),  # 15
    (-12.2714, 0.2, None),
    (22.0319, 1.8, 1.883),
    (-47.6732, 0.1, None),
    (2.5373, 2.4984, 1.883),
    (2.6547, 0.8, 1.51633),  # 20
    (0.0, 0.15, 1.51548),
    (0.0, 0.17, 1.521),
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
out["bf"] = float(lens.bfl)
out["fg1"] = float(build(ROWS[18:20]).fl_obj)
out["fg2"] = float(build(ROWS[16:18]).fl_obj)
out["fg3"] = float(build(ROWS[6:16]).fl_obj)
out["fg4"] = float(build(ROWS[3:6]).fl_obj)
out["fg5"] = float(build(ROWS[0:3]).fl_obj)
print(json.dumps(out))
