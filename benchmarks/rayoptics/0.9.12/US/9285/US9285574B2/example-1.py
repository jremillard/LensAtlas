"""Projection zoom lens, 19 elements, 1.522 to 1 mm, f/2.5 to 2.418. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 0.05  # no value depends on it

POSITIONS = {  # d10, d12, d16, d18, d25, d37, d43
    1: (0.273, 1.793, 1.048, 1.201, 1.115, 1.518, 0.014),
    2: (0.273, 2.681, 0.699, 0.662, 1.768, 0.866, 0.015),
    3: (0.273, 3.76, 0.051, 0.231, 2.263, 0.37, 0.015),
}


def rows(d10, d12, d16, d18, d25, d37, d43):
    """Surfaces 1 to 43: radius (0 is flat), thickness, index."""
    return [
        (4.362, 0.431, 1.5168),  # 1
        (36.099, 0.028, None),
        (3.804, 0.159, 1.72342),
        (2.054, 0.434, None),
        (6.595, 0.131, 1.497),  # 5
        (2.358, 0.363, None),
        (0.0, 0.114, 1.497),
        (3.294, 0.479, None),
        (-2.49, 0.108, 1.69895),
        (0.0, d10, None),  # 10
        (-3.77, 0.179, 1.64769),
        (-2.155, d12, None),
        (9.862, 0.103, 1.72825),
        (3.516, 0.057, None),
        (3.517, 0.275, 1.5168),  # 15
        (-5.872, d16, None),
        (4.94, 0.173, 1.8061),
        (-11.784, d18, None),
        (-3.722, 0.08, 1.497),
        (2.179, 0.298, None),  # 20
        (-2.517, 0.084, 1.437),
        (-10.727, 0.382, None),
        (4.525, 0.243, 1.54072),
        (-3.225, 0.113, None),
        (0.0, d25, None),  # 25
        (0.0, 0.21, 1.437),
        (-2.15, 0.092, None),
        (-1.933, 0.084, 1.8061),
        (0.0, 0.086, None),
        (7.108, 0.206, 1.437),  # 30
        (-3.633, 0.317, None),
        (5.414, 0.239, 1.497),
        (-3.755, 0.028, None),
        (0.0, 0.093, 1.8061),
        (2.49, 0.143, None),  # 35
        (4.738, 0.2, 1.497),
        (-5.893, d37, None),
        (2.685, 0.225, 1.497),
        (-48.402, 0.511, None),
        (0.0, 3.305, 1.5168),  # 40
        (0.0, 0.142, None),
        (0.0, 0.085, 1.48749),
        (0.0, d43, None),  # 43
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
