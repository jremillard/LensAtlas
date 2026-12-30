"""Zoom lens for a television endoscope, 22.636 to 42.793 mm, f/4.9 to 9.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d11, d16, d18
    1: (5.134, 7.527, 2.171, 14.09885),
    2: (7.703, 1.251, 5.879, 13.72724),
}


def rows(d8, d11, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.484, None),  # 1
        (0.0, 0.8, 1.51633),
        (0.0, 2.8, None),
        (0.0, 1.0, 1.51633),
        (0.0, 3.1, None),  # 5
        (13.71, 1.37, 1.72),
        (-13.71, 1.0, 1.78472),
        (0.0, d8, None),
        (-6.812, 1.5, 1.84666),
        (-3.705, 0.8, 1.62374),  # 10
        (8.719, d11, None),
        (18.929, 2.76, 1.62041),
        (-13.442, 0.2, None),
        (9.197, 4.71, 1.51633),
        (-9.197, 0.8, 1.85026),  # 15
        (23.081, d16, None),
        (0.0, 1.0, 1.51633),
        (0.0, d18, None),  # 18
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
