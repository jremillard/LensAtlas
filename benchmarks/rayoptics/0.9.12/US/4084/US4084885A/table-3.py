"""US4084885A/table-3: microscope objective, 9 elements, 3.175 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here
EPD = 5.0824

ROWS = [  # radius (0 is flat), thickness, index
    (-5.564, 0.65, 1.58784),  # 1
    (-150.0, 1.3, 1.58406),
    (-9.587, 6.22, None),
    (23.792, 0.65, 1.7408),
    (8.019, 1.9, 1.48043),  # 5
    (-21.618, 0.13, None),
    (7.517, 3.95, 1.48043),
    (-7.442, 1.3, 1.6965),
    (-114.7, 0.13, None),
    (7.815, 2.55, 1.7335),  # 10
    (-50.93, 1.3, 1.8051),
    (698.9, 0.38, None),
    (1.946, 1.9, 1.58894),
    (2.453, 0.3, None),
    (0.0, 0.17, 1.526),  # 15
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
