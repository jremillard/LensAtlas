"""US11002950B2/objective-2: microscope objective, 15 elements, 45 mm, NA 0.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 31.5

ROWS = [  # radius (0 is flat), thickness, index
    (84.8721, 7.965, 1.755),  # 1
    (66.2821, 2.9851, 1.65412),
    (344.2673, 0.1, None),
    (37.523, 7.9831, 1.43875),
    (-473.887, 0.1, None),  # 5
    (29.2068, 11.0349, 1.43875),
    (-112.9107, 10.1457, 1.6516),
    (11.8433, 2.9996, None),
    (-21.6635, 1.3618, 1.61336),
    (16.9256, 7.2911, 1.43875),  # 10
    (-23.9625, 0.1, None),
    (82.8972, 4.8199, 1.43875),
    (-46.8362, 0.1, None),
    (-118.9664, 8.4043, 1.6968),
    (33.6197, 14.5453, 1.497),  # 15
    (-14.4057, 5.1924, 1.52249),
    (-21.6715, 0.1, None),
    (259.4907, 2.4849, 1.6968),
    (57.0645, 3.0, 1.43875),
    (-93.3157, 0.1, None),  # 20
    (21.6693, 10.0857, 1.6516),
    (32.8824, 13.0344, 1.755),
    (21.3341, 5.0, None),
    (0.0, 0.17, 1.521),
    (0.0, 0.0, None),  # 25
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
out["fg1"] = float(build(ROWS[11:23]).fl_obj)
out["fg2"] = float(build(ROWS[5:11]).fl_obj)
out["fg3"] = float(build(ROWS[0:5]).fl_obj)
print(json.dumps(out))
