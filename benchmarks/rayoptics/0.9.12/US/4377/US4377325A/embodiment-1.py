"""Zoom lens, 10 elements, 102.57 to 193 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d11, d17
    1: (5.616, 37.409, 6.759, 110.196248),
    2: (26.691, 16.335, 27.833, 109.94765),
    3: (41.826, 1.199, 42.968, 109.948388),
}


def rows(d3, d8, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (106.068, 8.16, 1.63854),  # 1
        (-89.917, 2.56, 1.6398),
        (430.595, d3, None),
        (630.592, 1.58, 1.47069),
        (53.66, 5.28, None),  # 5
        (-51.723, 1.49, 1.56873),
        (57.981, 6.4, 1.64769),
        (-167.369, d8, None),
        (97.414, 1.51, 1.80518),
        (42.127, 7.99, 1.64328),  # 10
        (-90.745, d11, None),
        (53.361, 3.89, 1.617),
        (2063.483, 5.93, None),
        (-72.391, 2.09, 1.56732),
        (59.667, 7.4, None),  # 15
        (-75.87, 5.74, 1.6516),
        (-43.246, d17, None),  # 17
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
