"""US9746658B2/objective-16: microscope objective, 25 elements, 4.5 mm, NA 1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 11.7

ROWS = [  # radius (0 is flat), thickness, index
    (53.5056, 2.741, 1.88306),  # 1
    (-64.1504, 0.1, None),
    (12.0682, 2.076, 1.73806),
    (15.448, 0.8, 1.43876),
    (10.7606, 2.177, None),  # 5
    (41.8941, 0.8, 1.75504),
    (12.7149, 3.245, None),
    (-14.1045, 0.8, 1.60303),
    (-123.54, 15.497, None),
    (43.4343, 0.8, 1.49702),  # 10
    (14.2396, 4.969, None),
    (-11.7279, 2.12, 1.73806),
    (33.1761, 4.491, 1.60303),
    (-22.1833, 2.268, None),
    (-170.5645, 11.959, 1.43876),  # 15
    (-20.4571, 2.386, 1.75504),
    (-24.1614, 0.1, None),
    (111.0317, 8.731, 1.43876),
    (-25.9302, 0.1, None),
    (-27.274, 0.8, 1.75504),  # 20
    (-109.2684, 0.1, None),
    (90.2641, 12.129, 1.43876),
    (-23.9768, 1.331, 1.75504),
    (-93.4075, 4.073, 1.84676),
    (-50.0401, 2.993, None),  # 25
    (61.1831, 14.17, 1.43876),
    (-33.3718, 0.837, 1.63779),
    (-112.1092, 4.715, 1.43876),
    (-45.7927, 0.1, None),
    (72.7399, 6.993, 1.5691),  # 30
    (-149.0681, 0.8, 1.63779),
    (215.652, 0.122, None),
    (30.4567, 10.007, 1.5691),
    (-164.1406, 0.891, 1.63779),
    (45.2412, 0.222, None),  # 35
    (13.0577, 11.171, 1.5691),
    (16.1435, 0.144, None),
    (6.8342, 6.054, 1.88306),
    (3.2441, 0.652, 1.51635),
    (0.0, 0.362, 1.51486),  # 40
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
