"""US7019910B2/table-2: microscope objective, 16 elements, 3.1746 mm, NA 0.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given here
EPD = 3.5219

ROWS = [  # radius (0 is flat), thickness, index
    (-7.184, 1.45, 1.508551),  # 1
    (-4.663, 0.07, None),
    (-4.808, 1.1, 1.468033),
    (4.808, 0.23, None),
    (5.304, 1.6, 1.508551),  # 5
    (10.147, 10.75, None),
    (0.0, 3.2, 1.468033),
    (-9.841, 0.2, None),
    (-48.002, 1.85, 1.508551),
    (11.542, 2.401, None),  # 10
    (0.0, 2.0, 1.508551),
    (15.505, 0.07, None),
    (13.243, 5.8, 1.468033),
    (-9.697, 0.5, None),
    (-8.878, 2.0, 1.508551),  # 15
    (19.52, 0.08, None),
    (19.519, 5.0, 1.468033),
    (-19.519, 0.2, None),
    (29.454, 5.5, 1.468033),
    (-15.102, 0.17, None),  # 20
    (-14.742, 2.0, 1.508551),
    (15.642, 0.36, None),
    (16.51, 4.9, 1.468033),
    (-44.046, 0.2, None),
    (16.433, 6.02, 1.468033),  # 25
    (-21.292, 0.22, None),
    (-20.111, 2.0, 1.508551),
    (9.922, 0.24, None),
    (10.203, 5.34, 1.468033),
    (-36.517, 0.3, None),  # 30
    (8.912, 3.2, 1.508551),
    (31.861, 7.7, None),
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
print(json.dumps(out))
