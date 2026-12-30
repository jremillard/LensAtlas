"""Wide-angle zoom lens, 13 elements, 20 to 28 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d24
    1: (9.24, 36.33564),
    2: (1.0, 43.91195),
}


def rows(d11, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (49.83, 7.0, 1.6031),  # 1
        (146.93, 0.2, None),
        (36.34, 1.5, 1.7725),
        (14.78, 12.0, None),
        (691.03, 1.5, 1.7545),  # 5
        (22.5, 3.5, None),
        (-1130.81, 2.0, 1.7106),
        (-100.57, 1.0, 1.6405),
        (75.01, 0.15, None),
        (25.69, 3.0, 1.7174),  # 10
        (98.99, d11, None),
        (221.86, 1.5, 1.5176),
        (-76.93, 0.1, None),
        (29.4, 2.0, 1.5176),
        (854.04, 0.1, None),  # 15
        (17.24, 2.0, 1.5176),
        (103.13, 3.29, None),
        (-27.45, 2.0, 1.8052),
        (-25.61, 0.8, 1.7569),
        (20.55, 2.03, None),  # 20
        (-112.1, 1.5, 1.5168),
        (-21.36, 0.1, None),
        (73.05, 2.55, 1.5168),
        (-19.53, d24, None),  # 24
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
print(json.dumps(out))
