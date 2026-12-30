"""Zoom lens, 25 elements, 103 to 387.99 mm, f/4.6 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d17, d35, d38, d42
    1: (1.5, 2.48427, 43.90944, 2.14279, 9.85398, 30.76333),
    2: (34.93259, 18.46128, 24.14038, 5.9002, 3.8427, 36.80909),
    3: (51.0, 29.95595, 1.5, 2.11356, 12.42643, 43.15893),
}


def rows(d4, d9, d17, d35, d38, d42):
    """Surfaces 1 to 46: radius (0 is flat), thickness, index."""
    return [
        (294.7249, 4.6, 1.48749),  # 1
        (-1000.0, 0.15, None),
        (141.5731, 5.9, 1.43385),
        (0.0, d4, None),
        (80.5202, 5.7, 1.49782),  # 5
        (-1012.9343, 1.8, 1.834),
        (57.2316, 0.2, None),
        (53.8652, 6.8, 1.437),
        (-5797.7083, d9, None),
        (130.273, 4.8, 1.72047),  # 10
        (-69.0469, 1.3, 1.49782),
        (72.3815, 3.194, None),
        (-153.7759, 1.2, 1.6516),
        (38.0, 3.1, 1.85478),
        (90.1995, 3.588, None),  # 15
        (-63.7942, 1.2, 1.755),
        (157.6117, d17, None),
        (129.1207, 3.5, 1.59319),
        (-140.7152, 0.15, None),
        (60.0694, 4.0, 1.49782),  # 20
        (-1651.577, 0.15, None),
        (39.8879, 4.1, 1.49782),
        (163.2683, 2.145, None),
        (-220.5817, 1.6, 1.95375),
        (106.9215, 4.078, None),  # 25
        (0.0, 11.253, None),
        (4136.1631, 2.463, 1.85478),
        (-99.1304, 0.2, None),
        (114.5157, 1.2, 1.95375),
        (35.7902, 2.748, None),  # 30
        (57.1849, 5.3, 1.61272),
        (-38.4615, 1.0, 1.801),
        (-115.9224, 1.0, None),
        (37.5625, 2.8, 1.6968),
        (86.8987, d35, None),  # 35
        (98.0479, 2.6, 1.8061),
        (-83.3333, 1.1, 1.76385),
        (37.9496, d38, None),
        (266.0993, 3.3, 1.54814),
        (-38.2062, 4.12, None),  # 40
        (-32.0966, 1.1, 1.76385),
        (153.754, d42, None),
        (300.8153, 5.156, 1.673),
        (-65.2552, 0.2, None),
        (-101.2915, 1.4, 1.5186),  # 45
        (200.0, 31.205, None),  # 46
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
