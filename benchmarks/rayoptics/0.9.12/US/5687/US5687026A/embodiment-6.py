"""Zoom lens, 16 elements, 200 to 400 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d20, d27
    1: (10.3275, 106.50741, 215.299744),
    2: (25.82401, 43.77857, 262.532162),
    3: (10.51197, 15.17606, 306.446816),
}


def rows(d14, d20, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (255.6537, 5.6, 1.86994),  # 1
        (126.3852, 19.6, 1.593189),
        (2784.8019, 111.47385, None),
        (386.5664, 5.6, 1.90265),
        (193.1585, 15.6, 1.49782),  # 5
        (-615.7456, 0.7, None),
        (194.4847, 13.3, 1.49782),
        (-533.1285, 33.28333, None),
        (816.4898, 4.4, 1.622801),
        (59.761, 7.0, 1.80384),  # 10
        (92.4724, 12.0, None),
        (-99.5035, 4.4, 1.620409),
        (160.9973, 8.9, 1.805182),
        (-1340.1601, d14, None),
        (0.0, 7.1, None),  # 15
        (-173.853, 4.4, 1.6172),
        (-733.3478, 4.4, None),
        (-420.9292, 13.3, 1.804109),
        (-56.6412, 3.6, 1.622801),
        (176.8655, d20, None),  # 20
        (715.3496, 18.0, 1.603001),
        (-53.8376, 4.0, 1.86994),
        (-236.939, 2.0, None),
        (815.8506, 13.0, 1.49782),
        (-95.1784, 0.5, None),  # 25
        (543.7465, 8.0, 1.58144),
        (-445.7085, d27, None),  # 27
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
