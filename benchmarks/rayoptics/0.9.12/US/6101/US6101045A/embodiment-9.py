"""Zoom lens, 15 elements, 200.02 to 390.04 mm, f/5.8 to 7.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14, d22, d27
    1: (38.133, 26.579, 18.711, 68.46302),
    2: (62.301, 12.154, 8.969, 91.42942),
    3: (78.623, 3.802, 0.999, 107.7473),
}


def rows(d10, d14, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (240.822, 2.5, 1.7495),  # 1
        (118.569, 0.1, None),
        (118.569, 8.0, 1.4952),
        (-196.862, 0.2, None),
        (100.147, 7.0, 1.48749),  # 5
        (-271.323, 2.0, 1.66446),
        (2446.723, 3.0, None),
        (-121.797, 5.0, 1.7569),
        (-89.356, 1.926, 1.705),
        (-130.709, d10, None),  # 10
        (-85.703, 1.4, 1.6968),
        (63.693, 4.35, None),
        (86.379, 2.4, 1.7552),
        (-403.613, d14, None),
        (-101.095, 1.5, 1.84666),  # 15
        (51.784, 2.7, None),
        (398.268, 3.0, 1.5927),
        (-59.574, 1.4, None),
        (90.912, 2.4, 1.54072),
        (-116.354, 0.1, None),  # 20
        (50.397, 4.5, 1.48749),
        (-55.3, d22, None),
        (168.915, 1.2, 1.7545),
        (31.943, 3.3, None),
        (-222.323, 3.2, 1.67339),  # 25
        (-28.24, 1.21, 1.6968),
        (602.824, d27, None),  # 27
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
