"""US12498553B2/example-3: microscope objective, 17 elements, 2 mm, NA 1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.8

ROWS = [  # radius (0 is flat), thickness, index
    (8.581, 9.01, 1.8548),  # 1
    (24.035, 1.33, 1.9037),
    (2.969, 2.18, None),
    (-2.713, 8.01, 1.8548),
    (22.161, 5.07, 1.623),  # 5
    (-7.299, 0.2, None),
    (-31.942, 0.95, 1.691),
    (12.569, 4.83, 1.4388),
    (-8.793, 0.96, 1.7432),
    (-22.711, 0.2, None),  # 10
    (68.478, 2.13, 1.7408),
    (-36.385, 0.2, None),
    (17.813, 6.32, 1.4339),
    (-11.812, 0.95, 1.741),
    (-59.19, 0.2, None),  # 15
    (12.641, 6.73, 1.4339),
    (-21.72, 0.95, 1.7205),
    (-145.94, 0.2, None),
    (10.916, 6.38, 1.4343),
    (-17.353, 0.96, 1.6127),  # 20
    (37.924, 0.3, None),
    (9.178, 2.54, 1.5924),
    (40.868, 0.2, None),
    (2.884, 2.79, 1.9538),
    (2.353, 0.6, 1.54),  # 25
    (0.0, 0.04, 1.5148),
    (0.0, 0.17, 1.5244),
    (0.0, 0.1, 1.5148),
    (0.0, 0.00296, None),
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
print(json.dumps(out))
