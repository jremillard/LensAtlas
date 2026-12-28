"""US12372768B2/objective-2: microscope objective, 11 elements, 8.997 mm, NA 0.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 9.8967

ROWS = [  # radius (0 is flat), thickness, index
    (9.5936, 3.3809, 1.81643),  # 1
    (0.0, 1.2064, 1.7434),
    (6.2403, 4.2895, None),
    (-6.2637, 1.5, 1.67717),
    (21.2324, 4.925, 1.62033),  # 5
    (-9.2998, 0.317, None),
    (40.0417, 3.8454, 1.43986),
    (-11.0436, 1.502, 1.62409),
    (54.2778, 0.4311, None),
    (19.8121, 2.6729, 1.49846),  # 10
    (-57.8054, 1.603, None),
    (54.1718, 1.5715, 1.61669),
    (11.6881, 5.0365, 1.43986),
    (-33.9655, 0.7708, None),
    (16.0029, 2.5, 1.75844),  # 15
    (88.3803, 0.371, None),
    (13.0336, 9.9104, 1.88815),
    (11.5092, 3.4666, None),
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
out["fg1"] = float(build(ROWS[14:18]).fl_obj)
out["fg2"] = float(build(ROWS[11:14]).fl_obj)
out["fg3"] = float(build(ROWS[9:11]).fl_obj)
out["fg4"] = float(build(ROWS[6:9]).fl_obj)
out["fg5"] = float(build(ROWS[3:6]).fl_obj)
out["fg6"] = float(build(ROWS[0:3]).fl_obj)
print(json.dumps(out))
