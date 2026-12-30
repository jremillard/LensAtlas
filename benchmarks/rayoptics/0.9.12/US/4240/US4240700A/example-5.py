"""Zoom lens, 11 elements, 28.98 to 77.5 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d21
    1: (0.78, 17.85, 21.91, 42.182095),
    2: (11.68, 6.95, 12.33, 51.759075),
    3: (17.66, 0.97, 2.43, 61.665844),
}


def rows(d3, d9, d11, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (42.227, 1.39, 1.84666),  # 1
        (33.485, 7.28, 1.6968),
        (208.25, d3, None),
        (131.553, 1.2, 1.883),
        (17.279, 7.02, None),  # 5
        (-76.95, 1.19, 1.816),
        (42.13, 0.1, None),
        (30.339, 4.0, 1.80518),
        (-2221.231, d9, None),
        (73.84, 3.84, 1.744),  # 10
        (-248.553, d11, None),
        (49.7, 1.61, 1.816),
        (245.0, 0.16, None),
        (35.991, 2.92, 1.7725),
        (-146.696, 1.14, None),  # 15
        (-57.377, 11.02, 1.80518),
        (27.625, 3.41, None),
        (-65.656, 2.34, 1.841),
        (-32.889, 0.1, None),
        (-106.721, 2.32, 1.816),  # 20
        (-46.694, d21, None),  # 21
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
