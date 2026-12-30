"""Zoom lens, 24 elements, 103 to 387.97 mm, f/4.62 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d17, d24, d33, d36, d40
    1: (1.5, 1.5, 43.89766, 5.39936, 4.09244, 3.86242, 31.85464),
    2: (32.48957, 17.0431, 26.47342, 2.02596, 4.40192, 3.56442, 37.09707),
    3: (46.50401, 25.5663, 1.5, 8.22461, 2.07438, 5.13972, 48.10496),
}


def rows(d4, d9, d17, d24, d33, d36, d40):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (254.5101, 4.35, 1.48749),  # 1
        (-4661.3201, 0.15, None),
        (88.411, 7.05, 1.43385),
        (400.7827, d4, None),
        (116.1, 4.7, 1.66382),  # 5
        (-419.065, 1.8, 1.79504),
        (46.0318, 0.823, None),
        (44.9547, 8.1, 1.43385),
        (-480.0222, d9, None),
        (92.7373, 5.1, 1.738),  # 10
        (-69.3366, 1.3, 1.59319),
        (71.8114, 3.466, None),
        (-140.3535, 1.2, 1.6968),
        (40.4618, 2.954, 1.85478),
        (100.3758, 3.486, None),  # 15
        (-63.7973, 1.2, 1.755),
        (234.6595, d17, None),
        (72.3324, 5.3, 1.59319),
        (-73.8019, 0.15, None),
        (42.6484, 4.5, 1.49782),  # 20
        (431.3957, 3.509, None),
        (-72.0238, 1.3, 2.001),
        (-4687.4044, 6.159, None),
        (0.0, d24, None),
        (71.8427, 3.621, 1.85478),  # 25
        (-106.9091, 0.399, None),
        (5385.8199, 1.2, 2.00069),
        (33.8729, 2.886, None),
        (57.6879, 4.9, 1.63854),
        (-39.0854, 1.0, 1.90366),  # 30
        (-96.1148, 1.0, None),
        (40.0604, 2.8, 1.72825),
        (79.7455, d33, None),
        (85.7638, 2.5, 1.85026),
        (-165.1788, 1.1, 1.76385),  # 35
        (33.7179, d36, None),
        (444.8513, 2.5, 1.72342),
        (-50.4431, 3.854, None),
        (-38.9881, 1.1, 1.76385),
        (100.0, d40, None),  # 40
        (143.1093, 6.156, 1.57957),
        (-60.5733, 3.433, None),
        (-86.3987, 1.4, 1.59349),
        (222.7374, 31.497, None),  # 44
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
