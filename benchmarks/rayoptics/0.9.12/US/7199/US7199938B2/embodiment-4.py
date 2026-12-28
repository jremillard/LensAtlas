"""US7199938B2/embodiment-4: microscope objective, 14 elements, 3 mm, NA 1.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.88

ROWS = [  # radius (0 is flat), thickness, index
    (14.1543, 3.164, 1.72825),  # 1
    (-16.9759, 5.8879, 1.603),
    (4.8977, 4.3186, None),
    (-5.361, 1.0, 1.673),
    (12.037, 4.7445, 1.603),  # 5
    (-8.2907, 0.6, None),
    (30.145, 3.1664, 1.43875),
    (-14.728, 0.2, None),
    (24.185, 1.0, 1.7725),
    (7.6815, 5.7494, 1.43875),  # 10
    (-13.606, 1.0, 1.61336),
    (-33.5309, 0.2, None),
    (8.1486, 5.4936, 1.43875),
    (-44.2904, 1.0, 1.738),
    (5.7635, 5.7745, 1.497),  # 15
    (-18.8405, 0.2, None),
    (23.2348, 1.8, 1.883),
    (-26.7849, 0.1, None),
    (2.407, 2.4611, 1.883),
    (2.3456, 0.68, 1.51633),  # 20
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
