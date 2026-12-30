"""Interchangeable zoom part and relay for a television camera, 8.5 to 55 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28  # not given in the patent
EPD = 0.42  # no value depends on it

POSITIONS = {  # d13, d20, d23
    1: (0.92, 0.75, 47.97),
    2: (45.42, 2.08, 2.14),
}


def rows(d13, d20, d23):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (87.9, 2.5, 1.6968),  # 1
        (34.0, 12.8, None),
        (-79.1, 2.25, 1.6516),
        (143.6, 0.2, None),
        (62.6, 5.0, 1.69895),  # 5
        (123.3, 15.5, None),
        (398.7, 7.75, 1.56873),
        (-64.4, 0.2, None),
        (85.2, 2.5, 1.80518),
        (41.1, 14.25, 1.56873),  # 10
        (-115.3, 0.2, None),
        (39.5, 5.5, 1.48749),
        (75.5, d13, None),
        (53.5, 1.0, 1.7725),
        (17.6, 5.6, None),  # 15
        (-19.2, 0.9, 1.816),
        (24.4, 3.3, 1.92286),
        (-144.7, 2.0, None),
        (-38.9, 1.0, 1.6968),
        (-627.9, d20, None),  # 20
        (117.9, 1.0, 1.7552),
        (34.6, 6.25, 1.6228),
        (-35.3, d23, None),
        (-44.1, 7.0, 1.53256),
        (-20.9, 1.5, 1.8061),  # 25
        (-40.6, 0.2, None),
        (121.4, 8.0, 1.53256),
        (-64.8, 55.0, None),
        (210.5, 1.8, 1.8061),
        (41.1, 1.0, None),  # 30
        (43.8, 8.25, 1.60311),
        (-156.9, 0.2, None),
        (65.9, 4.25, 1.48749),
        (202.1, 0.65, None),
        (51.4, 1.5, 1.80518),  # 35
        (29.4, 8.0, 1.6228),
        (-185.2, 44.72936, None),  # 37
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
