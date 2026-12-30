"""Zoom lens, 10 elements, 9.75 to 28 mm, f/1.2 to 1.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.49  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (34.62, 1.5, 0.1785488),
    2: (17.104, 7.658, 0.1782903),
    3: (2.0, 22.905, 0.1782912),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-89.12, 1.3, 1.72),  # 1
        (15.712, 3.1, 1.80518),
        (31.817, d3, None),
        (-544.624, 1.0, 1.80518),
        (23.604, 3.9, 1.713),  # 5
        (-47.153, 0.1, None),
        (29.755, 3.0, 1.713),
        (-89.143, d8, None),
        (0.0, 1.5, None),
        (10.679, 2.6, 1.805),  # 10
        (15.476, 3.9, None),
        (-94.445, 1.5, 1.7569),
        (8.776, 2.6, None),
        (-87.603, 1.9, 1.713),
        (-18.464, 0.1, None),  # 15
        (21.281, 2.4, 1.713),
        (-26.956, 2.0, None),
        (0.0, 8.5, 1.45851),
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
