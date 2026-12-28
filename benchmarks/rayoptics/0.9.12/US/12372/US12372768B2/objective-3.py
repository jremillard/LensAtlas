"""US12372768B2/objective-3: microscope objective, 11 elements, 8.997 mm, NA 0.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 11.6961

ROWS = [  # radius (0 is flat), thickness, index
    (9.4276, 3.2353, 1.81643),  # 1
    (40.2859, 1.1255, 1.7434),
    (6.3324, 5.506, None),
    (-6.284, 1.541, 1.67717),
    (36.3792, 5.4442, 1.6052),  # 5
    (-9.3665, 0.2, None),
    (53.6246, 4.9398, 1.43986),
    (-10.6634, 1.0, 1.62409),
    (500.0, 0.2007, None),
    (20.1597, 3.3187, 1.57098),  # 10
    (-87.9055, 0.2295, None),
    (31.8199, 1.0, 1.64132),
    (11.0138, 5.457, 1.43986),
    (-61.0527, 1.3465, None),
    (16.7783, 2.7935, 1.82017),  # 15
    (59.6793, 0.2237, None),
    (12.167, 8.4722, 1.8976),
    (10.2076, 3.4661, None),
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
