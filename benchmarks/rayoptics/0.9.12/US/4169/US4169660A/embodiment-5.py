"""Zoom lens, 11 elements, 100 to 190.975 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d20
    1: (91.4175, 121.592854),
    2: (39.3864, 147.365915),
    3: (0.3654, 184.264438),
}


def rows(d9, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (186.079, 18.6, 1.60311),  # 1
        (8785.22, 3.9, None),
        (847.055, 4.2, 1.6935),
        (66.572, 18.9, None),
        (562.782, 4.2, 1.713),  # 5
        (128.685, 16.0, None),
        (97.596, 16.7, 1.59507),
        (6520.952, 2.5, 1.58913),
        (239.914, d9, None),
        (274.822, 9.7, 1.62041),  # 10
        (-245.372, 2.8, 1.80518),
        (-527.7, 0.3, None),
        (78.69, 13.6, 1.51454),
        (776.541, 0.3, None),
        (53.662, 12.5, 1.51823),  # 15
        (98.753, 11.4, None),
        (556.455, 3.6, 1.80518),
        (46.886, 14.4, None),
        (157.306, 10.5, 1.66446),
        (-157.664, d20, None),  # 20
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
