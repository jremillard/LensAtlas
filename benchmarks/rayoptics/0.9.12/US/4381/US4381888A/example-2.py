"""Wide-angle lens, 13 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (4.7267, 0.2859, 1.65844),  # 1
    (9.4579, 0.0057, None),
    (1.7204, 0.0857, 1.713),
    (0.8059, 0.3409, None),
    (2.2325, 0.0686, 1.7725),  # 5
    (0.8596, 0.2231, None),
    (4.852, 0.1429, 1.6825),
    (-4.1846, 0.0743, None),
    (1.692, 0.0571, 1.7725),
    (0.6736, 0.1781, None),  # 10
    (2.0083, 0.2287, 1.69895),
    (-2.5651, 0.6362, 1.58921),
    (-0.8941, 0.1142, None),
    (8.63, 0.4174, 1.51633),
    (-0.9149, 0.0571, 1.7552),  # 15
    (4.8257, 0.0457, None),
    (-2.7075, 0.1372, 1.51633),
    (-1.2062, 0.0057, None),
    (-1.9853, 0.0571, 1.8061),
    (1.6297, 0.3545, 1.51633),  # 20
    (-1.0958, 0.0057, None),
    (-58.306, 0.1887, 1.7725),
    (-2.0181, 2.108768, None),  # 23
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
