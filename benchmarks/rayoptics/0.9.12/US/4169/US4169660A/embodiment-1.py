"""Zoom lens, 9 elements, 100 to 190.975 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18
    1: (91.3324, 121.034432),
    2: (39.3014, 146.855142),
    3: (0.2804, 183.845257),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (222.515, 22.8, 1.60311),  # 1
        (-1136.472, 1.9, None),
        (6006.076, 4.2, 1.6968),
        (66.208, 18.9, None),
        (638.292, 4.2, 1.713),  # 5
        (157.237, 15.8, None),
        (102.236, 10.8, 1.74077),
        (198.108, d8, None),
        (183.442, 12.5, 1.52),
        (-619.365, 0.3, None),  # 10
        (81.072, 13.6, 1.52),
        (919.732, 0.3, None),
        (56.898, 12.5, 1.52),
        (97.45, 10.8, None),
        (1417.995, 4.2, 1.80518),  # 15
        (49.4, 14.4, None),
        (193.094, 10.5, 1.64831),
        (-126.146, d18, None),  # 18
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
