"""Zoom projection lens, 13 elements, 55.87 to 92.5 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d27, d29
    1: (6.7, 26.63, 10.56, 3.537451),
    2: (30.55, 3.83, 16.29, 2.97499),
}


def rows(d4, d10, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (95.131, 3.0, 1.78472),  # 1
        (56.899, 2.0, None),
        (63.005, 10.9, 1.6968),
        (-338.163, d4, None),
        (796.702, 1.6, 1.497),  # 5
        (29.716, 9.8, None),
        (-45.343, 1.3, 1.497),
        (72.031, 0.2, None),
        (54.448, 2.5, 1.7495),
        (390.826, d10, None),  # 10
        (0.0, 17.7, None),
        (-28.802, 11.9, 1.5168),
        (-36.578, 1.6, None),
        (66.302, 13.5, 1.497),
        (-79.659, 0.6, None),  # 15
        (73.506, 8.6, 1.497),
        (-3758.63, 3.6, None),
        (-80.693, 3.2, 1.8042),
        (-2013.269, 17.6, None),
        (102.089, 3.7, 1.7725),  # 20
        (50.32, 4.3, None),
        (114.274, 11.1, 1.4565),
        (-57.604, 2.6, None),
        (-46.139, 3.7, 1.834),
        (-78.213, 0.3, None),  # 25
        (108.833, 12.9, 1.4565),
        (-87.624, d27, None),
        (0.0, 88.0, 1.5168),
        (0.0, d29, None),  # 29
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
