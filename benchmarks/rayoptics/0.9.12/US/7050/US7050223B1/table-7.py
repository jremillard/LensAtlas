"""US7050223B1/table-7: microscope objective, 18 elements, 1.33 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 266.0  # nm
STOP = 1  # not given here
EPD = 2.4001

ROWS = [  # radius (0 is flat), thickness, index
    (31.4479, 1.7, 1.499683),  # 1
    (-3.4871, 1.01, 1.462093),
    (4.5195, 7.3016, None),
    (-14.9886, 1.0, 1.499683),
    (5.397, 2.32, 1.462093),  # 5
    (-3.5393, 1.0, 1.499683),
    (6.0019, 1.5628, None),
    (767.1858, 2.2117, 1.499683),
    (14.2067, 3.0, 1.462093),
    (-13.2319, 0.2, None),  # 10
    (29.6393, 2.5, 1.462093),
    (-10.6335, 0.1, None),
    (-54.4105, 1.5, 1.499683),
    (8.6827, 4.52, 1.462093),
    (-9.6857, 1.5, 1.499683),  # 15
    (-48.8685, 0.2, None),
    (13.1275, 3.91, 1.462093),
    (-9.6704, 1.5, 1.499683),
    (5.8544, 4.01, 1.462093),
    (-17.398, 0.4, None),  # 20
    (5.5472, 4.01, 1.462093),
    (-7.1241, 1.2, 1.499683),
    (3.5785, 0.1, None),
    (2.4758, 1.6752, 1.462093),
    (13.2444, 0.1, None),  # 25
    (1.0164, 0.9862, 1.499683),
    (1.0196, 0.3913, None),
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
