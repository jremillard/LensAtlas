"""Zoom lens, 8 elements, 15.8 to 8.2 mm, f/1.52 to 1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.41  # no value depends on it

POSITIONS = {  # d4, d8, d9, d17, d19
    1: (8.663, 2.6, 1.6, 2.0, 0.2546786),
    2: (4.533, 6.73, 1.498, 2.102, 0.2543881),
    3: (1.0, 10.263, 1.718, 1.882, 0.254177),
}


def rows(d4, d8, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (21.865, 1.2, 1.84666),  # 1
        (15.309, 1.2, None),
        (18.469, 4.6, 1.713),
        (-87.899, d4, None),
        (-96.202, 0.9, 1.713),  # 5
        (7.61, 1.8, None),
        (7.573, 2.3, 1.84666),
        (8.174, d8, None),
        (0.0, d9, None),
        (9.203, 3.2, 1.7725),  # 10
        (-30.213, 2.0, None),
        (-9.498, 2.9, 1.84666),
        (11.899, 0.9, None),
        (155.257, 3.4, 1.7725),
        (-10.43, 0.1, None),  # 15
        (11.492, 4.2, 1.7725),
        (-188.336, d17, None),
        (0.0, 8.6, 1.5168),
        (0.0, d19, None),  # 19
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
