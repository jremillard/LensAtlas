"""Projection zoom lens, 17 elements, 49.91 to 37.433 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14, d18, d20, d41
    1: (73.201, 8.778, 1.774, 95.165, 0.458),
    2: (76.67, 51.988, 0.7, 49.56, 0.171),
    3: (79.716, 96.263, 0.939, 2.0, 0.364),
}


def rows(d9, d14, d18, d20, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.0, None),  # 1
        (186.74, 9.584, 1.5168),
        (926.947, 1.027, None),
        (144.8, 6.331, 1.72916),
        (68.908, 16.304, None),  # 5
        (475.595, 5.279, 1.497),
        (80.715, 13.958, None),
        (-491.983, 6.595, 1.497),
        (118.972, d9, None),
        (-307.05, 4.552, 1.7495),  # 10
        (154.496, 2.063, None),
        (162.293, 13.088, 1.7725),
        (-123.074, 8.506, None),
        (0.0, d14, None),
        (-130.304, 4.473, 1.51742),  # 15
        (170.265, 8.036, None),
        (697.642, 6.451, 1.497),
        (-237.197, d18, None),
        (185.561, 11.818, 1.497),
        (-135.635, d20, None),  # 20
        (-182.455, 3.132, 1.43875),
        (87.554, 2.033, None),
        (88.095, 5.152, 1.834),
        (594.283, 11.627, None),
        (0.0, 77.292, None),  # 25
        (-71.456, 3.962, 1.883),
        (160.745, 2.231, None),
        (176.802, 9.72, 1.43875),
        (-81.398, 0.889, None),
        (122.868, 10.184, 1.497),  # 30
        (-126.617, 0.7, None),
        (126.09, 3.903, 1.883),
        (74.016, 4.239, None),
        (98.949, 10.067, 1.497),
        (-212.746, 0.7, None),  # 35
        (162.467, 5.95, 1.497),
        (-554.06, 19.0, None),
        (0.0, 116.5, 1.5168),
        (0.0, 5.0, None),
        (0.0, 3.0, 1.48749),  # 40
        (0.0, d41, None),  # 41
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
