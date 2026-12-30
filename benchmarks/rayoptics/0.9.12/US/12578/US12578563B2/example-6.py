"""Zoom lens, 21 elements, 103 to 388 mm, f/4.79 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d8, d15, d19, d24, d31, d35, d39
    1: (1.5, 2.78743, 43.10977, 1.5, 2.78339, 2.91369, 11.77968, 30.82578),
    2: (51.41466, 21.86893, 22.5055, 7.74332, 1.5, 7.2397, 4.36491, 33.91392),
    3: (74.36616, 38.13088, 1.5, 4.48521, 13.17816, 2.04512, 10.41687, 33.05806),
}


def rows(d2, d8, d15, d19, d24, d31, d35, d39):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (125.992, 7.5, 1.48749),  # 1
        (2337.2446, d2, None),
        (56.6122, 6.7, 1.43385),
        (405.7473, 0.2, None),
        (285.7363, 1.8, 1.834),  # 5
        (45.4031, 0.4, None),
        (45.3768, 8.1, 1.43385),
        (-985.401, d8, None),
        (-121.3238, 1.3, 1.49782),
        (45.246, 3.913, None),  # 10
        (-219.1132, 1.4, 1.755),
        (41.5079, 5.122, 2.001),
        (-205.7641, 2.09, None),
        (-70.1006, 1.3, 1.72916),
        (222.9918, d15, None),  # 15
        (68.7539, 4.155, 1.497),
        (-1376.4126, 0.2, None),
        (70.828, 4.774, 1.497),
        (-198.7875, d19, None),
        (50.2645, 3.67, 1.49782),  # 20
        (159.3159, 2.838, None),
        (-111.4927, 1.4, 1.48749),
        (-1001.6428, 3.0, None),
        (0.0, d24, None),
        (118.9159, 1.3, 2.00069),  # 25
        (39.7302, 2.777, None),
        (59.189, 6.75, 1.603),
        (-33.1056, 1.2, 1.834),
        (-79.3818, 1.0, None),
        (48.9629, 3.035, 1.738),  # 30
        (135.6871, d31, None),
        (144.8538, 3.713, 1.738),
        (-56.0133, 1.018, None),
        (-54.2284, 1.1, 1.7725),
        (40.7236, d35, None),  # 35
        (-78.3572, 2.539, 1.68893),
        (-49.2437, 10.535, None),
        (-37.591, 1.1, 1.76385),
        (-159.9882, d39, None),
        (121.2724, 4.09, 1.60342),  # 40
        (-528.7246, 32.801, None),  # 41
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
