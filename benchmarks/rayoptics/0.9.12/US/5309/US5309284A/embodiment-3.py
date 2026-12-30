"""Zoom lens, 16 elements, 82 to 196 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7, d14, d19, d29
    1: (11.5124, 1.7464, 3.6885, 25.2046, 18.0534, 55.5654),
    2: (11.5124, 1.7464, 40.347, 2.4627, 4.1368, 55.5654),
}


def rows(d2, d5, d7, d14, d19, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (117.844, 9.0, 1.49782),  # 1
        (-626.477, d2, None),
        (71.341, 3.3, 1.80458),
        (53.845, 11.7, 1.49782),
        (496.989, d5, None),  # 5
        (776.214, 3.4, 1.54814),
        (160.373, d7, None),
        (-230.819, 2.0, 1.64),
        (47.716, 5.2, None),
        (-103.789, 2.0, 1.64),  # 10
        (41.122, 5.6, 1.7847),
        (-1618.243, 2.5, None),
        (-69.912, 2.5, 1.64),
        (533.755, d14, None),
        (0.0, 3.8, 1.51835),  # 15
        (-105.011, 0.2, None),
        (120.951, 7.8, 1.51835),
        (-42.049, 2.3, 1.80458),
        (-87.139, d19, None),
        (33.95, 7.0, 1.49782),  # 20
        (96.663, 0.2, None),
        (48.492, 5.0, 1.53996),
        (75.627, 1.5, None),
        (66.027, 3.0, 1.80458),
        (37.614, 17.6, None),  # 25
        (66.518, 5.5, 1.62588),
        (-70.641, 4.45, None),
        (-31.553, 3.0, 1.79668),
        (-98.825, d29, None),  # 29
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
print(json.dumps(out))
