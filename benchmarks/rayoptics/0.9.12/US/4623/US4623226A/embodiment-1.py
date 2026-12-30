"""Zoom lens, 11 elements, 67 to 194 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d11, d21
    1: (1.943, 39.245, 1.19, 38.60806),
    2: (25.47, 15.718, 10.896, 38.60977),
    3: (39.29, 1.898, 1.19, 38.61522),
}


def rows(d5, d10, d11, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (331.09, 5.0, 1.48749),  # 1
        (-155.08, 0.12, None),
        (74.92, 7.2, 1.48749),
        (-127.01, 2.45, 1.78472),
        (-706.62, d5, None),  # 5
        (9262.44, 1.45, 1.8061),
        (38.03, 4.0, None),
        (-41.65, 1.45, 1.72),
        (38.76, 3.7, 1.84666),
        (-158.75, d10, None),  # 10
        (0.0, d11, None),
        (47.95, 4.2, 1.617),
        (-92.26, 0.44, None),
        (40.905, 5.08, 1.6228),
        (144.573, 1.58, None),  # 15
        (-105.17, 3.32, 1.92286),
        (294.51, 49.462, None),
        (-18.59, 2.5, 1.8061),
        (-36.39, 0.15, None),
        (115.91, 5.0, 1.58267),  # 20
        (-48.38, d21, None),  # 21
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
