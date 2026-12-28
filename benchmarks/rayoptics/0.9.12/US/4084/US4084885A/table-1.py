"""US4084885A/table-1: microscope objective, 9 elements, 5 mm, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here
EPD = 7.5209

ROWS = [  # radius (0 is flat), thickness, index
    (-8.41, 1.0, 1.58784),  # 1
    (-25.0, 2.0, 1.58406),
    (-11.86, 9.8, None),
    (38.54, 1.0, 1.7408),
    (13.98, 3.0, 1.48043),  # 5
    (-42.52, 0.2, None),
    (10.75, 6.2, 1.48043),
    (-10.66, 2.0, 1.6965),
    (-247.5, 0.22, None),
    (12.57, 4.0, 1.73335),  # 10
    (-82.28, 2.0, 1.8051),
    (200.2, 0.6, None),
    (2.611, 3.0, 1.58894),
    (3.18, 0.7, None),
    (0.0, 0.17, 1.5265),  # 15
    (0.0, 0.0, None),
]


def build(table, epd, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {}
out["f"] = float(lens.fl_obj)
out["bf"] = float(lens.bfl)
out["fg1"] = float(build(ROWS[12:14], 1.0).fl_obj)
out["fg2"] = float(build(ROWS[9:12], 1.0).fl_obj)
out["fg3"] = float(build(ROWS[6:9], 1.0).fl_obj)
out["fg4"] = float(build(ROWS[3:6], 1.0).fl_obj)
out["fg5"] = float(build(ROWS[0:3], 1.0).fl_obj)
print(json.dumps(out))
