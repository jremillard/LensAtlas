"""US6822805B2/data-1: microscope objective, 18 elements, 1.8 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given here
EPD = 3.2492

ROWS = [  # radius (0 is flat), thickness, index
    (2.526, 2.53, 1.508551),  # 1
    (2.11, 0.7, None),
    (-2.503, 0.7, 1.468033),
    (3.929, 5.21, None),
    (0.0, 2.79, 1.468033),  # 5
    (-4.1, 0.59, None),
    (-3.179, 1.0, 1.508551),
    (13.25, 0.21, None),
    (14.513, 2.79, 1.468033),
    (-8.069, 0.14, None),  # 10
    (9.175, 4.02, 1.468033),
    (-8.107, 0.47, None),
    (-6.806, 1.0, 1.508551),
    (9.394, 0.21, None),
    (9.73, 4.65, 1.468033),  # 15
    (-7.998, 0.11, None),
    (-8.397, 1.0, 1.508551),
    (13.99, 0.1, None),
    (12.513, 4.04, 1.468033),
    (-10.732, 0.1, None),  # 20
    (35.892, 1.0, 1.508551),
    (6.835, 0.2, None),
    (6.916, 4.2, 1.468033),
    (-10.627, 0.21, None),
    (-10.072, 0.96, 1.508551),  # 25
    (101.798, 0.1, None),
    (10.53, 0.9, 1.508551),
    (4.509, 0.53, None),
    (5.379, 2.58, 1.468033),
    (-51.505, 0.1, None),  # 30
    (6.736, 1.74, 1.468033),
    (17.567, 0.1, None),
    (4.099, 1.82, 1.468033),
    (9.003, 0.1, None),
    (1.883, 1.87, 1.508551),  # 35
    (5.293, 0.26, None),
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
