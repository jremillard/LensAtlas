"""US12693507B2/example-2: microscope objective, 17 elements, 3.35 mm, NA 1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 8.71

ROWS = [  # radius (0 is flat), thickness, index
    (10.618, 1.0, 1.6638),  # 1
    (4.874, 4.45, 1.8548),
    (20.799, 1.0, 1.883),
    (5.941, 4.38, None),
    (-3.579, 3.11, 1.8061),  # 5
    (-155.535, 4.44, 1.4978),
    (-6.131, 0.2, None),
    (-14.492, 1.0, 1.7321),
    (19.624, 6.26, 1.4339),
    (-13.846, 0.65, None),  # 10
    (22.754, 8.1, 1.4339),
    (-10.896, 1.0, 1.7432),
    (-25.329, 0.2, None),
    (16.828, 8.17, 1.4339),
    (-25.009, 0.6, 1.673),  # 15
    (-94.36, 0.2, None),
    (14.741, 7.53, 1.4978),
    (-20.763, 1.0, 1.6127),
    (47.667, 1.6, 1.6638),
    (74.406, 0.2, None),  # 20
    (9.123, 3.19, 1.4978),
    (17.836, 0.2, None),
    (4.018, 4.09, 1.9538),
    (1.95, 0.71, 1.4585),
    (0.0, 0.1, 1.3985),  # 25
    (0.0, 0.17, 1.5244),
    (0.0, 0.23, 1.3985),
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
print(json.dumps(out))
