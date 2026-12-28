"""US5235465A/table-3: microscope objective, 11 elements, 6 mm, NA 0.41667. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 298.06  # nm
STOP = 1  # not given here
EPD = 4.9991

ROWS = [  # radius (0 is flat), thickness, index
    (-4.8104, 10.0, 1.488346),  # 1
    (-10.0548, 0.05, None),
    (12.191, 1.591, 1.488346),
    (50.2595, 11.113, None),
    (-4922.113, 0.9, 1.488346),  # 5
    (5.8344, 0.414, None),
    (5.4841, 3.286, 1.454404),
    (-7.2507, 0.21, None),
    (-6.1443, 0.9, 1.488346),
    (6.4636, 0.05, None),  # 10
    (5.8948, 2.764, 1.454404),
    (-10.7294, 0.05, None),
    (9.4355, 2.03, 1.454404),
    (-8.6648, 0.05, None),
    (-8.1467, 0.9, 1.488346),  # 15
    (2.9185, 0.084, None),
    (3.0536, 2.576, 1.454404),
    (-4.3454, 0.091, None),
    (-3.9558, 5.25, 1.488346),
    (-15.9784, 0.05, None),  # 20
    (1.5595, 2.15, 1.488346),
    (0.6642, 0.49887, None),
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
