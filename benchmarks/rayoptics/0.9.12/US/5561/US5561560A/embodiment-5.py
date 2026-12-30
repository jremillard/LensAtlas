"""Zoom lens, 28 elements, 12.29 to 212.6 mm, f/2.25 to 2.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.62  # no value depends on it

POSITIONS = {  # d16, d23, d30, d34, d52
    1: (5.229, 156.312, 4.5, 4.187, 58.572648),
    2: (45.807, 103.924, 10.638, 9.858, 58.568156),
    3: (85.494, 54.392, 8.307, 22.035, 58.579598),
    4: (107.474, 27.281, 3.788, 31.685, 58.570524),
    5: (113.414, 12.789, 4.5, 39.525, 58.55254),
    6: (117.047, 4.236, 4.5, 44.445, 58.533966),
}


def rows(d16, d23, d30, d34, d52):
    """Surfaces 1 to 52: radius (0 is flat), thickness, index."""
    return [
        (347.9, 4.3, 1.7725),  # 1
        (110.87, 43.0, None),
        (-370.66, 3.8, 1.7725),
        (1454.0, 1.0, None),
        (204.31, 12.8, 1.84666),  # 5
        (557.76, 3.5, None),
        (130.98, 23.0, 1.43875),
        (-1610.2, 0.2, None),
        (244.09, 3.7, 1.80518),
        (114.23, 10.0, None),  # 10
        (206.36, 16.0, 1.497),
        (-519.76, 0.2, None),
        (207.87, 11.8, 1.497),
        (-7658.5, 0.2, None),
        (169.77, 10.0, 1.618),  # 15
        (801.7, d16, None),
        (67.44, 3.0, 1.741),
        (47.16, 11.0, None),
        (-136.01, 2.0, 1.8061),
        (54.204, 8.7, None),  # 20
        (-64.952, 2.0, 1.72916),
        (54.638, 8.3, 1.84666),
        (-255.92, d23, None),
        (-177.15, 5.0, 1.497),
        (-90.538, 0.2, None),  # 25
        (1252.9, 2.4, 1.84666),
        (90.993, 11.5, 1.497),
        (-110.33, 0.2, None),
        (106.59, 8.0, 1.497),
        (-332.45, d30, None),  # 30
        (352.2, 6.0, 1.497),
        (-129.75, 0.2, None),
        (108.11, 6.0, 1.497),
        (0.0, d34, None),
        (0.0, 6.5, None),  # 35
        (-46.386, 2.0, 1.7725),
        (28.078, 7.4, 1.84666),
        (-111.79, 2.3, None),
        (-107.47, 2.0, 1.804),
        (87.536, 3.7, None),  # 40
        (-88.934, 10.0, 1.734),
        (-83.135, 10.0, None),
        (-206.76, 8.0, 1.5168),
        (-39.158, 0.2, None),
        (175.3, 5.0, 1.51742),  # 45
        (-545.11, 2.0, 1.83481),
        (41.015, 5.0, None),
        (-1096.5, 12.3, 1.5168),
        (-20.178, 2.0, 1.80518),
        (-41.301, 0.2, None),  # 50
        (100.26, 9.7, 1.5168),
        (-41.328, d52, None),  # 52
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
out["bf_1"] = None  # this program cannot calculate it
out["bf_2"] = None  # this program cannot calculate it
out["bf_3"] = None  # this program cannot calculate it
out["bf_4"] = None  # this program cannot calculate it
out["bf_5"] = None  # this program cannot calculate it
out["bf_6"] = None  # this program cannot calculate it
print(json.dumps(out))
