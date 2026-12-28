"""US12693507B2/table-3: microscope objective, 17 elements, 3.33 mm, NA 1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.658

ROWS = [  # radius (0 is flat), thickness, index
    (8.575, 5.0, 1.8548),  # 1
    (-11.123, 1.0, 1.7558),
    (9.741, 0.4, None),
    (20.0, 0.9, 1.7),
    (5.314, 2.82, None),  # 5
    (-3.661, 6.84, 1.8503),
    (-50.673, 4.32, 1.4343),
    (-7.227, 0.2, None),
    (-31.936, 1.0, 1.7321),
    (18.502, 4.11, 1.4343),  # 10
    (-19.684, 0.9, None),
    (19.992, 7.56, 1.4339),
    (-10.837, 1.0, 1.7432),
    (-32.209, 0.2, None),
    (82.523, 2.24, 1.795),  # 15
    (-150.0, 0.2, None),
    (14.842, 7.79, 1.4339),
    (-20.427, 0.6, 1.673),
    (42.665, 0.2, None),
    (14.801, 7.56, 1.4978),  # 20
    (-14.586, 0.95, 1.553),
    (-52.128, 0.2, None),
    (6.865, 3.35, 1.4978),
    (9.331, 0.15, None),
    (3.764, 3.57, 1.9538),  # 25
    (1.981, 0.7, 1.4585),
    (0.0, 0.1, 1.3985),
    (0.0, 0.17, 1.5244),
    (0.0, 0.23, 1.3985),
    (0.0, -0.00485, None),  # 30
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
