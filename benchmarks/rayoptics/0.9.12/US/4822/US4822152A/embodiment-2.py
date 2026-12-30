"""Zoom lens, 12 elements, 41.8 to 115.2 mm, f/4.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d19, d23
    1: (0.879, 9.411, 22.545, 8.018028),
    2: (5.423, 7.473, 10.934, 32.253879),
    3: (11.495, 5.293, 2.221, 66.861595),
}


def rows(d5, d10, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (576.703, 1.25, 1.84666),  # 1
        (52.295, 3.334, 1.6968),
        (315.082, 0.044, None),
        (34.136, 3.503, 1.51733),
        (-145.821, d5, None),  # 5
        (-46.75, 1.18, 1.7725),
        (15.696, 2.931, 1.80518),
        (57.301, 2.0, None),
        (-38.594, 1.141, 1.72916),
        (-54.32, d10, None),  # 10
        (0.0, 1.95, None),
        (133.176, 2.65, 1.67603),
        (-41.274, 0.165, None),
        (16.466, 3.5, 1.57863),
        (-123.275, 0.94, None),  # 15
        (-46.483, 1.649, 1.80518),
        (18.973, 2.409, None),
        (42.751, 3.296, 1.56732),
        (-28.426, d19, None),
        (-32.306, 4.0, 1.78472),  # 20
        (-19.556, 2.998, None),
        (-17.373, 1.288, 1.7725),
        (-465.852, d23, None),  # 23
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
