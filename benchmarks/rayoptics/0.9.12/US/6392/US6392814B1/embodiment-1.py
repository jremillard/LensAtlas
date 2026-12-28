"""US6392814B1/embodiment-1: microscope objective, 24 elements, 4.02 mm, NA 0.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.0  # nm
STOP = 1  # not given here
EPD = 4.421

ROWS = [  # radius (0 is flat), thickness, index
    (-28.1701, 2.0, 1.508569),  # 1
    (-4.5665, 1.3, 1.468016),
    (5.6201, 2.5, None),
    (-6.0366, 1.3, 1.468016),
    (25.3738, 3.1, 1.508569),  # 5
    (-8.1297, 0.3, None),
    (11.8642, 3.2, 1.508569),
    (-11.1236, 1.9, 1.468016),
    (38.8726, 11.5, None),
    (-8.3953, 1.35, 1.508569),  # 10
    (301.0727, 3.2, 1.468016),
    (-9.2155, 0.11, None),
    (45.5926, 1.3, 1.508569),
    (11.2815, 4.5, 1.474122),
    (-10.8989, 1.3, 1.508569),  # 15
    (13.8401, 1.5, None),
    (26.2162, 4.5, 1.468016),
    (-7.7813, 1.3, 1.508569),
    (14.8275, 1.1, None),
    (17.1234, 5.25, 1.468016),  # 20
    (-9.8383, 1.3, 1.508569),
    (13.7278, 4.5, 1.468016),
    (-64.334, 0.1, None),
    (28.3871, 4.55, 1.468016),
    (-17.6252, 1.35, 1.519923),  # 25
    (15.483, 4.9, 1.468016),
    (-50.5372, 0.15, None),
    (24.736, 4.5, 1.468016),
    (-15.6025, 1.3, 1.508569),
    (-47.9329, 0.15, None),  # 30
    (20.8995, 3.1, 1.468016),
    (46.04, 0.1, None),
    (9.2053, 4.1, 1.468016),
    (127.5017, 1.3, 1.508569),
    (24.4298, 7.485, None),  # 35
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
