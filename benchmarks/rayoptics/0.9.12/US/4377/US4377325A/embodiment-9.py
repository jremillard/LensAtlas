"""Zoom lens, 10 elements, 102.55 to 193 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d11, d17
    1: (6.315, 37.574, 24.17, 112.224021),
    2: (27.39, 16.5, 45.426, 111.894391),
    3: (42.525, 1.364, 60.381, 112.003819),
}


def rows(d3, d8, d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (110.546, 8.0, 1.60311),  # 1
        (-109.204, 2.49, 1.5927),
        (589.506, d3, None),
        (531.834, 1.58, 1.47069),
        (55.243, 5.23, None),  # 5
        (-50.403, 1.49, 1.56873),
        (48.592, 6.3, 1.61293),
        (-146.241, d8, None),
        (95.275, 1.51, 1.80518),
        (42.377, 8.0, 1.64328),  # 10
        (-93.466, d11, None),
        (57.906, 3.53, 1.72916),
        (81.621, 5.73, None),
        (-46.913, 2.04, 1.59551),
        (110.375, 5.9, None),  # 15
        (1179.425, 4.5, 1.72916),
        (-49.279, d17, None),  # 17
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
