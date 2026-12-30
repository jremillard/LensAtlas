"""Zoom lens, 13 elements, 28.8 to 194 mm, f/4.1 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21, d27
    1: (57.32, 0.72, 10.33, 7.052645),
    2: (13.75, 5.24, 1.25, 45.326948),
    3: (1.09, 1.0, 4.29, 97.001152),
}


def rows(d4, d15, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (1102.99, 1.8, 1.7725),  # 1
        (29.12, 3.98, None),
        (30.24, 5.5, 1.68893),
        (50.89, d4, None),
        (54.35, 2.96, 1.497),  # 5
        (-267.62, 0.09, None),
        (26.69, 4.0, 1.48749),
        (63.4, 0.09, None),
        (18.39, 4.72, 1.48749),
        (48.06, 3.3, None),  # 10
        (0.0, 2.52, None),
        (-703.3, 1.26, 1.834),
        (16.78, 1.18, None),
        (24.12, 2.83, 1.48749),
        (-123.77, d15, None),  # 15
        (49.06, 2.5, 1.53172),
        (-61.27, 0.07, None),
        (-107.95, 2.03, 1.7859),
        (59.74, 0.32, None),
        (111.87, 1.97, 1.56732),  # 20
        (-621.42, d21, None),
        (45.3, 3.86, 1.68893),
        (-105.41, 1.31, None),
        (-40.69, 1.34, 1.71299),
        (-127.98, 3.7, None),  # 25
        (-21.73, 1.67, 1.6968),
        (-135.01, d27, None),  # 27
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
