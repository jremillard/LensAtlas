"""Zoom lens, 13 elements, 38.961 to 101.995 mm, f/3.92 to 8.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d19, d25
    1: (4.82, 13.6289, 6.797089),
    2: (12.6413, 5.8075, 28.265585),
    3: (16.348, 2.1009, 49.667872),
}


def rows(d6, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (-270.801, 1.5, 1.84042),  # 1
        (27.974, 1.4, None),
        (30.217, 5.8, 1.49782),
        (-120.608, 0.1, None),
        (32.131, 5.5, 1.59319),  # 5
        (-94.084, d6, None),
        (-30.56, 1.2, 1.80411),
        (15.695, 3.0, 1.74077),
        (-63.482, 1.4, None),
        (-74.613, 1.5, 1.4645),  # 10
        (-22.711, 2.0, None),
        (0.0, 2.0, None),
        (-13.794, 5.7, 1.49782),
        (-9.913, 1.4, 1.84666),
        (-16.252, 0.1, None),  # 15
        (-46.718, 2.0, 1.48749),
        (-17.605, 0.1, None),
        (58.479, 1.7, 1.48749),
        (-51.884, d19, None),
        (-25.121, 3.0, 1.80518),  # 20
        (-20.048, 5.2, None),
        (-19.167, 1.3, 1.64),
        (-10668.908, 5.0, None),
        (-20.265, 1.4, 1.64),
        (-42.976, d25, None),  # 25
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
