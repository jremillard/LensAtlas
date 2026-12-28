"""US9939622B2/table-2: microscope system, 28 elements, 6.93 mm, NA 1.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 18.711

ROWS = [  # radius (0 is flat), thickness, index
    (-64.7513, 1.9637, 1.63779),  # 1
    (-22.3172, 0.8, 1.80106),
    (23.6041, 5.566, 1.63779),
    (79.6584, 11.383, None),
    (-20.1176, 3.819, 1.5691),  # 5
    (58.8374, 8.7784, 1.71303),
    (-31.427, 0.5, None),
    (-58480.0, 3.5938, 1.88306),
    (-65.6698, 0.1, None),
    (337.4047, 1.307, 1.88306),  # 10
    (11880.0, 0.1, None),
    (29.2843, 4.501, 1.63779),
    (64.0677, 0.8, 1.43876),
    (29.798, 12.191, None),
    (-36.5095, 0.8, 1.43876),  # 15
    (98.1191, 36.808, None),
    (111.4467, 0.8, 1.49702),
    (42.819, 12.023, None),
    (-24.2196, 0.8, 1.63779),
    (-173.91, 5.369, 1.49702),  # 20
    (-45.2239, 0.109, None),
    (-703.136, 18.873, 1.43876),
    (-27.2708, 1.141, 1.63779),
    (-34.7482, 0.1, None),
    (5115.0895, 14.175, 1.43876),  # 25
    (-42.4238, 0.8, 1.75504),
    (-98.172, 0.1, None),
    (175.818, 18.283, 1.43876),
    (-49.6803, 0.8, 1.75504),
    (-120.4805, 1.9, 1.84676),  # 30
    (-102.8362, 0.1, None),
    (63.7105, 21.32, 1.43876),
    (-104.0431, 0.8, 1.63779),
    (53.7158, 18.272, 1.43876),
    (-224.5778, 0.1, None),  # 35
    (335.2667, 5.076, 1.67276),
    (-306.7391, 0.1, None),
    (0.0, 2.0, 1.5229),
    (0.0, 0.1, None),
    (62.7471, 8.14, 1.5691),  # 40
    (203.5789, 0.1, None),
    (28.0325, 24.958, 1.5691),
    (33.6237, 0.671, None),
    (15.463, 14.37, 1.88306),
    (6.4511, 0.512, 1.51635),  # 45
    (0.0, 0.5, 1.51486),
    (0.0, 0.17, 1.52347),
    (0.0, -0.65426, None),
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
out["fg1"] = float(build(ROWS[31:45]).fl_obj)
out["fg2"] = float(build(ROWS[16:31]).fl_obj)
out["fg3"] = float(build(ROWS[0:16]).fl_obj)
print(json.dumps(out))
