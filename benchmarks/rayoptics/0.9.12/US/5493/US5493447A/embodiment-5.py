"""Zoom lens, 11 elements, 39 to 107 mm, f/4 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d14, d20
    1: (2.8209, 4.1692, 13.4931, 7.296275),
    2: (12.3285, 2.3803, 5.7744, 25.615072),
    3: (18.1683, 1.0066, 1.3083, 45.400249),
}


def rows(d5, d9, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (71.7679, 1.3, 1.80384),  # 1
        (25.5759, 2.7, 1.58913),
        (784.706, 0.1, None),
        (19.6084, 2.3, 1.62041),
        (31.7562, d5, None),  # 5
        (0.0, 1.5, None),
        (-19.1326, 1.0, 1.79668),
        (15.1569, 2.5, 1.79504),
        (-79.0196, d9, None),
        (911.4988, 2.0, 1.62041),  # 10
        (-23.8323, 0.1, None),
        (58.9542, 3.3, 1.5186),
        (-11.7249, 1.0, 1.78472),
        (-21.0244, d14, None),
        (-26.7893, 2.5, 1.78472),  # 15
        (-18.8191, 1.0, None),
        (-28.4817, 1.3, 1.713),
        (-164.5709, 4.4, None),
        (-16.2067, 1.2, 1.713),
        (-64.8034, d20, None),  # 20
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
out["bf_1"] = None  # this program cannot calculate it
out["bf_2"] = None  # this program cannot calculate it
out["bf_3"] = None  # this program cannot calculate it
print(json.dumps(out))
