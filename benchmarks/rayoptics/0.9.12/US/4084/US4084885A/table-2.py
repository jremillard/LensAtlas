"""US4084885A/table-2: microscope objective, 9 elements, 5 mm, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given here
EPD = 7.4881

ROWS = [  # radius (0 is flat), thickness, index
    (-8.0, 1.0, 1.55232),  # 1
    (-43.55, 2.0, 1.54765),
    (-11.196, 9.8, None),
    (41.4, 1.0, 1.74098),
    (16.807, 3.0, 1.43388),  # 5
    (-37.25, 0.2, None),
    (10.431, 6.2, 1.43388),
    (-10.897, 2.0, 1.69632),
    (-71.433, 0.2, None),
    (11.955, 4.0, 1.7337),  # 10
    (-33.982, 2.0, 1.8046),
    (110.7, 0.56, None),
    (2.668, 3.0, 1.61484),
    (2.999, 0.4, None),
    (0.0, 0.17, 1.52278),  # 15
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
