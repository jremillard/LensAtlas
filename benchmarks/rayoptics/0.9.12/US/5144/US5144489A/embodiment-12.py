"""Zoom lens, 10 elements, 32.801 to 83.008 mm, f/3.6 to 9.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (12.3786, 4.984459),
    2: (6.207, 20.848569),
    3: (1.5278, 51.278123),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (24.667, 3.3, 1.65844),  # 1
        (45.566, 2.6, None),
        (-29.557, 2.0, 1.84042),
        (14.0, 8.6, 1.58144),
        (-46.563, 0.6, None),  # 5
        (32.361, 1.8, 1.744),
        (0.0, 0.5, None),
        (0.0, 3.6, 1.54739),
        (-10.957, 1.7, 1.86074),
        (-17.338, 3.24, None),  # 10
        (0.0, 1.2, 1.86074),
        (-112.757, d12, None),
        (-34.637, 3.9, 1.67003),
        (-13.537, 1.5, None),
        (-12.91, 1.2, 1.80218),  # 15
        (-37.0, 3.5, None),
        (-14.0, 1.3, 1.59319),
        (-73.452, d18, None),  # 18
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
