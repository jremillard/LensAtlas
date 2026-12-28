"""US11808930B2/table-1: microscope objective, 7 elements, 24.188 mm, NA 0.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here
EPD = 12.599

ROWS = [  # radius (0 is flat), thickness, index
    (-19.284, 4.8, 1.689),  # 1
    (25.845, 5.0, 1.923),
    (503.91, 6.302, None),
    (-75.0, 5.0, 1.854),
    (47.877, 8.0, 1.713),  # 5
    (-29.419, 8.139, None),
    (79.625, 8.0, 1.594),
    (-24.927, 4.3, 1.755),
    (-98.282, 1.0, None),
    (32.856, 8.69, 1.729),  # 10
    (212.344, 35.77408, None),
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
out["fg1"] = float(build(ROWS[0:3], 1.0).fl_obj)
out["fg2"] = float(build(ROWS[3:11], 1.0).fl_obj)
out["fg3"] = float(build(ROWS[3:6], 1.0).fl_obj)
out["fg4"] = float(build(ROWS[6:9], 1.0).fl_obj)
out["fg5"] = float(build(ROWS[9:11], 1.0).fl_obj)
print(json.dumps(out))
