"""Zoom lens, 12 elements, 70 to 136 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18, d24
    1: (59.81, 7.07, 76.60568),
    2: (23.57, 3.65, 102.4257),
    3: (1.09, 1.01, 131.8904),
}


def rows(d8, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (165.272, 8.0, 1.72916),  # 1
        (-631.478, 0.2, None),
        (-6022.471, 3.0, 1.834),
        (44.679, 13.29, None),
        (-189.393, 2.8, 1.60311),  # 5
        (196.68, 6.62, None),
        (88.636, 6.5, 1.80518),
        (947.836, d8, None),
        (85.758, 6.0, 1.7725),
        (-380.923, 0.2, None),  # 10
        (80.988, 4.3, 1.67),
        (136.517, 0.2, None),
        (60.031, 4.2, 1.6968),
        (113.839, 8.03, None),
        (-182.989, 12.0, 1.80518),  # 15
        (44.92, 6.4, None),
        (189.55, 5.0, 1.67),
        (-70.132, d18, None),
        (385.777, 4.2, 1.56732),
        (-74.063, 0.2, None),  # 20
        (-95.217, 2.0, 1.816),
        (60.356, 1.2, None),
        (76.829, 4.5, 1.804),
        (-670.373, d24, None),  # 24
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
