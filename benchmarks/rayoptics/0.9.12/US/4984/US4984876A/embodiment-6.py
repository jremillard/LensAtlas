"""Zoom lens, 8 elements, 24.6 to 10.25 mm, f/1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d4, d8, d19
    1: (13.504, 3.2, 2.852468),
    2: (6.742, 13.695, 2.852305),
    3: (1.0, 17.408, 2.852316),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (28.367, 1.3, 1.84666),  # 1
        (18.677, 1.2, None),
        (21.798, 4.6, 1.713),
        (-103.356, d4, None),
        (-67.611, 1.0, 1.713),  # 5
        (9.766, 1.7, None),
        (9.581, 2.3, 1.84666),
        (11.184, d8, None),
        (0.0, 1.5, None),
        (10.9, 3.5, 1.78831),  # 10
        (-53.032, 2.9, None),
        (-11.953, 4.3, 1.84666),
        (13.464, 0.8, None),
        (64.746, 3.1, 1.78831),
        (-13.641, 0.1, None),  # 15
        (12.387, 3.0, 1.78831),
        (52.57, 2.0, None),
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
