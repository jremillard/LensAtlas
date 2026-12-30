"""Zoom lens, 21 elements, 51.232 to 145.394 mm, f/2.87 to 2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d19, d24
    1: (2.06, 21.105581, 22.336643, 6.0),
    2: (16.910997, 15.711455, 12.579772, 6.3),
    3: (31.761994, 2.005624, 12.145747, 5.588859),
}


def rows(d7, d14, d19, d24):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (122.31, 2.0, 1.8061),  # 1
        (53.362, 7.72, 1.48749),
        (444.274, 0.1, None),
        (85.639, 5.5, 1.48749),
        (301.165, 0.1, None),  # 5
        (60.663, 7.9, 1.497),
        (-496.555, d7, None),
        (0.0, 1.0, 1.6968),
        (33.092, 3.756, None),
        (-65.199, 1.0, 1.7725),  # 10
        (30.164, 4.83, 1.84666),
        (-349.974, 1.794, None),
        (-43.054, 1.0, 1.6968),
        (-446.234, d14, None),
        (-227.824, 3.0, 1.713),  # 15
        (-57.775, 0.1, None),
        (66.707, 6.11, 1.56883),
        (-44.938, 1.0, 1.84666),
        (-151.305, d19, None),
        (0.0, 1.5, None),  # 20
        (34.955, 5.0, 1.497),
        (0.0, 0.1, None),
        (37.428, 4.5, 1.83481),
        (41.536, d24, None),
        (0.0, 3.66, 1.7552),  # 25
        (-40.657, 1.0, 1.58144),
        (59.714, 3.899, None),
        (-212.739, 1.0, 1.713),
        (40.152, 2.899, None),
        (134.158, 2.58, 1.67003),  # 30
        (-61.715, 0.1, None),
        (44.038, 5.43, 1.497),
        (-25.258, 2.0, 1.84666),
        (65.279, 4.942, None),
        (49.057, 3.34, 1.92286),  # 35
        (-233.149, 4.345, None),
        (-33.155, 1.5, 1.6968),
        (-51.112, 29.992776, None),
        (0.0, 2.8, 1.5168),
        (0.0, 1.0, None),  # 40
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
