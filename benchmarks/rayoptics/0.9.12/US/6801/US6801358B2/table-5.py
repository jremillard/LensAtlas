"""US6801358B2/table-5: catadioptric microscope objective, 17 elements, 10.719 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.304  # nm
STOP = 1
EPD = 0.53594

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 35.063, None),  # 1: stop
    (527.763, 4.0, 1.560287),
    (-32.542, 8.204, None),
    (572.044, 2.0, 1.560287),
    (16.118, 1.447, None),  # 5
    (17.545, 5.0, 1.501235),
    (-65.29, 35.838, None),
    (0.0, 0.0, "mirror"),
    (0.0, -96.873, None),
    (-795.11, -10.0, 1.560287),  # 10
    (92.663, -199.957, None),
    (64.768, -8.0, 1.560287),
    (281.874, -14.019, None),
    (38.871, -9.0, 1.560287),
    (80.841, 9.0, "mirror"),  # 15
    (38.871, 14.019, None),
    (281.874, 8.0, 1.560287),
    (64.768, 199.957, None),
    (92.663, 10.0, 1.560287),
    (-795.11, 96.873, None),  # 20
    (0.0, 9.399, None),
    (-16.045, 2.0, 1.560287),
    (24.034, 0.217, None),
    (24.751, 4.0, 1.501235),
    (-16.515, 22.166, None),  # 25
    (38.99, 4.0, 1.560287),
    (41.231, 164.091, None),
    (1232.004, 10.0, 1.560287),
    (-95.859, 1.0, None),
    (79.148, 9.0, 1.560287),  # 30
    (-1367.718, 33.541, None),
    (-59.58, 4.0, 1.560287),
    (201.391, 45.68, None),
    (173.228, 4.5, 1.560287),
    (58.668, 7.5, None),  # 35
    (-127.932, 6.0, 1.560287),
    (-41.246, 1.0, None),
    (31.082, 9.0, 1.560287),
    (153.068, 1.0, None),
    (17.627, 12.491, 1.560287),  # 40
    (35.39, 11.566, None),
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
        if index == "mirror":
            sm.add_surface([radius, thickness, "REFL"])
        else:
            sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {}
out["bf"] = abs(float(lens.bfl))
print(json.dumps(out))
