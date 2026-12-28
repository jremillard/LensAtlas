"""US9746658B2/objective-17: microscope objective, 27 elements, 4.5 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 12.6

ROWS = [  # radius (0 is flat), thickness, index
    (119.1973, 1.975, 1.88306),  # 1
    (-84.2007, 0.1, None),
    (66.6667, 1.594, 1.88306),
    (0.0, 0.1, None),
    (12.8173, 2.006, 1.73806),  # 5
    (16.2941, 0.8, 1.43876),
    (10.885, 2.263, None),
    (44.8729, 0.8, 1.75504),
    (14.2645, 2.657, None),
    (-20.0, 0.8, 1.60303),  # 10
    (36.3192, 14.625, None),
    (94.8995, 1.098, 1.73806),
    (310.2945, 0.8, 1.49702),
    (21.6113, 4.211, None),
    (-10.2792, 2.153, 1.73806),  # 15
    (-1332.6436, 4.184, 1.60303),
    (-19.2575, 2.752, None),
    (-110.2738, 12.324, 1.43876),
    (-20.7355, 2.654, 1.75504),
    (-23.7108, 0.324, None),  # 20
    (185.2953, 10.684, 1.43876),
    (-22.902, 0.81, 1.75504),
    (-74.3029, 0.1, None),
    (65.8296, 14.393, 1.43876),
    (-26.328, 0.918, 1.75504),  # 25
    (-108.1782, 3.796, 1.84676),
    (-57.6791, 2.077, None),
    (61.796, 16.963, 1.43876),
    (-34.7896, 0.801, 1.63779),
    (-115.7137, 5.342, 1.43876),  # 30
    (-47.7991, 0.1, None),
    (70.9607, 6.879, 1.5691),
    (-143.4114, 0.8, 1.63779),
    (199.1341, 0.1, None),
    (30.2445, 9.957, 1.5691),  # 35
    (-156.9755, 0.811, 1.63779),
    (47.9736, 0.1, None),
    (13.3647, 11.223, 1.5691),
    (18.2608, 0.101, None),
    (7.0457, 6.13, 1.88306),  # 40
    (3.2573, 0.541, 1.51635),
    (0.0, 0.25, 1.51486),
    (0.0, 0.17, 1.52347),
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
