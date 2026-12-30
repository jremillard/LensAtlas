"""Zoom lens, 10 elements, 9.75 to 28 mm, f/1.43 to 2.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.49  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (29.369, 1.8, 0.3966796),
    2: (14.887, 10.015, 0.3967062),
    3: (2.4, 30.358, 0.396442),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-80.935, 1.3, 1.6935),  # 1
        (13.284, 3.2, 1.80518),
        (27.117, d3, None),
        (-246.316, 1.0, 1.80518),
        (21.404, 3.5, 1.6935),  # 5
        (-46.664, 0.1, None),
        (31.748, 2.7, 1.6935),
        (-61.913, d8, None),
        (0.0, 1.4, None),
        (8.2, 3.2, 1.805),  # 10
        (16.211, 1.0, None),
        (66.876, 1.8, 1.7569),
        (6.077, 2.2, None),
        (-24.816, 1.7, 1.6935),
        (-13.364, 0.1, None),  # 15
        (18.135, 2.2, 1.6935),
        (-125.171, 2.0, None),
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
