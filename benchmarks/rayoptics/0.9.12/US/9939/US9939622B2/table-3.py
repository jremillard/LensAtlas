"""US9939622B2/table-3: microscope system, 23 elements, 5.7 mm, NA 1.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 12.54

ROWS = [  # radius (0 is flat), thickness, index
    (-60.2158, 1.8218, 1.80106),  # 1
    (-17.5946, 0.8, 1.63779),
    (19.0111, 6.6958, None),
    (-17.0454, 7.43, 1.5691),
    (48.7177, 9.5728, 1.71303),  # 5
    (-29.6073, 0.6, None),
    (121.8691, 3.525, 1.88306),
    (-54.2902, 11.22, None),
    (-34.3345, 0.8, 1.43876),
    (132.8169, 29.556, None),  # 10
    (95.6489, 0.8, 1.49702),
    (31.9133, 12.712, None),
    (-21.5497, 1.77, 1.63779),
    (-388.5025, 4.821, 1.49702),
    (-36.2738, 0.494, None),  # 15
    (-219.9035, 20.083, 1.43876),
    (-24.7353, 2.0, 1.63779),
    (-31.1155, 0.1, None),
    (-826.8075, 8.514, 1.43876),
    (-39.6122, 2.0, 1.75504),  # 20
    (-107.0438, 0.1, None),
    (302.3318, 11.5, 1.43876),
    (-40.0262, 2.0, 1.75504),
    (-76.9804, 0.1, None),
    (67.8512, 11.647, 1.43876),  # 25
    (-86.0405, 2.0, 1.63779),
    (59.2521, 8.781, 1.43876),
    (-332.2263, 0.1, None),
    (302.4966, 4.365, 1.67276),
    (-166.2986, 0.1, None),  # 30
    (0.0, 2.0, 1.52289),
    (0.0, 3.868, None),
    (90.9917, 9.7, 1.5691),
    (-805.2777, 0.842, None),
    (29.4368, 24.859, 1.5691),  # 35
    (35.5773, 0.482, None),
    (15.5683, 14.311, 1.88306),
    (14.1824, 1.076, 1.51635),
    (0.0, 0.5, 1.51486),
    (0.0, 0.17, 1.52347),  # 40
    (0.0, -0.53797, None),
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
out["fg1"] = float(build(ROWS[24:38]).fl_obj)
out["fg2"] = float(build(ROWS[10:24]).fl_obj)
out["fg3"] = float(build(ROWS[0:10]).fl_obj)
print(json.dumps(out))
