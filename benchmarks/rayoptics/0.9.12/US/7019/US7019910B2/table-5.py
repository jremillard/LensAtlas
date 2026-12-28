"""US7019910B2/table-5: microscope objective, 20 elements, 1 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given here
EPD = 1.799

ROWS = [  # radius (0 is flat), thickness, index
    (33.0, 1.7, 1.508551),  # 1
    (-7.5116, 0.1993, None),
    (-6.1983, 1.0, 1.468033),
    (3.7004, 0.05, None),
    (3.0606, 1.5, 1.508551),  # 5
    (3.663, 9.0, None),
    (-6.8053, 1.0, 1.508551),
    (12.1375, 0.1151, None),
    (14.6005, 2.0, 1.468033),
    (-6.8762, 0.05, None),  # 10
    (-7.368, 1.0, 1.508551),
    (6.2817, 1.8263, None),
    (62.2415, 3.8, 1.468033),
    (-11.5539, 0.1, None),
    (-92.3864, 1.5, 1.508551),  # 15
    (9.7847, 0.05, None),
    (9.7847, 4.2788, 1.468033),
    (-6.1198, 0.05, None),
    (-6.1198, 1.5, 1.508551),
    (-11.9103, 0.1, None),  # 20
    (12.9233, 3.4593, 1.468033),
    (-10.8133, 0.5016, None),
    (-8.4705, 1.5, 1.508551),
    (10.1508, 0.05, None),
    (10.1508, 4.0274, 1.468033),  # 25
    (-9.4708, 0.05, None),
    (-9.4708, 1.5, 1.508551),
    (10.9741, 0.157, None),
    (11.5633, 4.3403, 1.468033),
    (-9.9453, 0.5, None),  # 30
    (8.9154, 3.3201, 1.468033),
    (-15.241, 0.05, None),
    (-15.241, 1.2, 1.508551),
    (4.2122, 0.05, None),
    (4.1705, 2.2, 1.468033),  # 35
    (19.1192, 0.1, None),
    (3.0395, 2.0, 1.468033),
    (4.6344, 0.2, None),
    (1.2832, 1.3417, 1.508551),
    (1.3406, 0.384, None),  # 40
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
print(json.dumps(out))
