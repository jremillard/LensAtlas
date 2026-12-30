"""Telephoto lens, 10 elements, 266.35 to 295 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d15, d18
    1: (3.0, 22.0, 103.7088),
    2: (14.76, 10.24, 103.7009),
}


def rows(d10, d15, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (140.872, 16.0, 1.4952),  # 1
        (-447.513, 0.42, None),
        (115.956, 14.5, 1.4952),
        (-701.292, 2.52, None),
        (-474.476, 3.7, 1.6815),  # 5
        (170.954, 78.0, None),
        (-131.706, 2.5, 1.65446),
        (-216.4, 1.35, None),
        (111.332, 4.0, 1.60311),
        (508.815, d10, None),  # 10
        (-1256.8, 6.5, 1.71736),
        (-65.525, 1.85, 1.60311),
        (366.046, 3.15, None),
        (-228.633, 1.7, 1.67),
        (66.759, d15, None),  # 15
        (1084.8, 7.0, 1.60311),
        (-42.017, 1.6, 1.65446),
        (-79.965, d18, None),  # 18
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
