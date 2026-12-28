"""US7199938B2/embodiment-5: microscope objective, 15 elements, 3 mm, NA 1.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.88

ROWS = [  # radius (0 is flat), thickness, index
    (37.0389, 2.0, 1.71736),  # 1
    (-68.0322, 0.2, None),
    (32.7452, 1.8273, 1.76182),
    (-18.2004, 5.1244, 1.603),
    (5.3141, 3.4411, None),  # 5
    (-4.8256, 1.0, 1.673),
    (12.4876, 4.4483, 1.603),
    (-8.7883, 0.6, None),
    (57.8878, 3.778, 1.43875),
    (-13.0557, 0.2, None),  # 10
    (24.4287, 1.0, 1.7725),
    (7.745, 6.3342, 1.43875),
    (-14.1749, 1.0, 1.61336),
    (-17.1629, 0.2, None),
    (9.0082, 5.5975, 1.43875),  # 15
    (-21.9651, 1.0, 1.738),
    (7.0662, 5.8105, 1.497),
    (-15.9174, 0.2, None),
    (47.1096, 1.8, 1.883),
    (-21.7926, 0.1, None),  # 20
    (2.6944, 2.5787, 1.883),
    (3.5871, 0.8, 1.51633),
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
out["fg1"] = float(build(ROWS[20:22]).fl_obj)
out["fg2"] = float(build(ROWS[18:20]).fl_obj)
out["fg3"] = float(build(ROWS[8:18]).fl_obj)
out["fg4"] = float(build(ROWS[5:8]).fl_obj)
out["fg5"] = float(build(ROWS[0:5]).fl_obj)
print(json.dumps(out))
