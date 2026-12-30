"""Zoom lens, 28 elements, 12.18 to 210.74 mm, f/2.25 to 2.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.61  # no value depends on it

POSITIONS = {  # d16, d23, d32, d34, d52
    1: (5.184, 157.382, 4.5, 4.542, 54.98),
    2: (48.355, 106.587, 11.461, 5.204, 54.98),
    3: (88.132, 56.814, 7.206, 19.455, 54.98),
    4: (107.889, 26.992, 4.094, 32.702, 54.98),
    5: (114.57, 13.007, 4.5, 39.531, 54.98),
    6: (118.268, 4.404, 4.5, 44.436, 54.98),
}


def rows(d16, d23, d32, d34, d52):
    """Surfaces 1 to 52: radius (0 is flat), thickness, index."""
    return [
        (349.4, 4.3, 1.7725),  # 1
        (110.7, 43.0, None),
        (-373.76, 3.8, 1.7725),
        (1484.1, 1.0, None),
        (203.22, 12.8, 1.84666),  # 5
        (546.38, 3.5, None),
        (126.25, 21.0, 1.43875),
        (-4532.2, 0.2, None),
        (228.12, 3.7, 1.80518),
        (111.4, 10.0, None),  # 10
        (197.2, 15.0, 1.497),
        (-483.95, 0.2, None),
        (219.35, 10.3, 1.497),
        (-7105.3, 0.2, None),
        (165.95, 10.0, 1.618),  # 15
        (612.97, d16, None),
        (61.662, 3.0, 1.741),
        (46.954, 10.0, None),
        (-151.15, 2.0, 1.8061),
        (51.978, 8.7, None),  # 20
        (-72.054, 2.0, 1.72916),
        (49.07, 8.3, 1.84666),
        (-483.4, d23, None),
        (-149.71, 5.0, 1.497),
        (-90.44, 0.2, None),  # 25
        (0.0, 2.4, 1.84666),
        (98.116, 11.0, 1.497),
        (-95.63, 0.2, None),
        (118.93, 7.5, 1.497),
        (-191.5, 0.2, None),  # 30
        (104.98, 7.7, 1.497),
        (-223.96, d32, None),
        (417.53, 4.5, 1.497),
        (-465.56, d34, None),
        (0.0, 6.5, None),  # 35
        (-41.887, 2.0, 1.7725),
        (26.882, 7.4, 1.84666),
        (-113.43, 2.3, None),
        (-100.95, 2.0, 1.804),
        (79.216, 3.7, None),  # 40
        (-85.895, 10.0, 1.734),
        (-67.941, 10.0, None),
        (-202.2, 8.0, 1.5168),
        (-37.675, 0.2, None),
        (177.29, 5.0, 1.51742),  # 45
        (-434.79, 2.0, 1.83481),
        (38.009, 5.0, None),
        (3150.4, 12.3, 1.5168),
        (-20.114, 2.0, 1.80518),
        (-39.369, 0.2, None),  # 50
        (91.817, 9.7, 1.5168),
        (-40.904, d52, None),  # 52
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
out["bf_5"] = focus(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_6"] = focus(lens)
print(json.dumps(out))
