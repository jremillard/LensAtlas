"""Zoom projection lens, 15 elements, 55.83 to 92.72 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d31, d33
    1: (3.6, 28.32, 10.0, 9.732757),
    2: (24.6284, 7.2592, 20.9021, 9.261304),
}


def rows(d4, d14, d31, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (85.995, 2.9, 1.78472),  # 1
        (53.333, 2.6, None),
        (55.903, 10.7, 1.6968),
        (24386.946, d4, None),
        (201.376, 5.2, 1.7725),  # 5
        (-4186.792, 1.0, None),
        (95.797, 2.2, 1.497),
        (29.92, 14.4, None),
        (-77.957, 2.5, 1.7725),
        (87.234, 1.7, None),  # 10
        (58.021, 5.9, 1.84666),
        (-343.528, 1.7, None),
        (-55.209, 2.4, 1.835),
        (916.12, d14, None),
        (0.0, 18.2, None),  # 15
        (-29.443, 11.2, 1.5168),
        (-37.176, 1.5, None),
        (62.585, 12.8, 1.497),
        (-77.869, 0.6, None),
        (73.217, 8.2, 1.497),  # 20
        (-228.864, 3.4, None),
        (-75.455, 3.0, 1.8042),
        (553.971, 16.5, None),
        (106.906, 3.5, 1.7725),
        (47.664, 4.1, None),  # 25
        (144.895, 10.5, 1.4565),
        (-68.374, 2.5, None),
        (-51.129, 3.5, 1.834),
        (-72.664, 0.3, None),
        (66.746, 12.2, 1.4565),  # 30
        (-139.985, d31, None),
        (0.0, 88.0, 1.5168),
        (0.0, d33, None),  # 33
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
print(json.dumps(out))
