"""Zoom lens, 12 elements, 82 to 195 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (4.409, 30.98, 11.897, 55.391886),
    2: (26.751, 17.429, 3.105, 55.39158),
    3: (37.624, 1.718, 7.943, 55.390776),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (87.373, 3.95, 1.51633),  # 1
        (284.393, 0.1, None),
        (69.12, 2.3, 1.80518),
        (46.684, 8.05, 1.48749),
        (-1885.831, d5, None),  # 5
        (-161.88, 1.7, 1.6968),
        (46.01, 4.45, None),
        (-60.0, 1.5, 1.6968),
        (40.111, 3.8, 1.80518),
        (-1590.0, d10, None),  # 10
        (114.3, 5.0, 1.58913),
        (-42.52, 1.6, 1.80518),
        (-83.0, d13, None),
        (39.214, 4.1, 1.58913),
        (-2275.0, 1.79, None),  # 15
        (-269.221, 2.1, 1.80518),
        (269.221, 32.87, None),
        (71.7, 3.5, 1.62588),
        (-265.0, 8.45, None),
        (-30.398, 1.7, 1.8061),  # 20
        (-79.717, d21, None),  # 21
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
