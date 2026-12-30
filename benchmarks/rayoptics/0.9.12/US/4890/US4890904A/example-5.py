"""Zoom lens, 17 elements, 28.67 to 132 mm, f/4 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d18, d30
    1: (1.0, 20.71, 11.0, 36.981378),
    2: (13.5, 10.0, 5.7, 59.547378),
    3: (36.52, 3.0, 1.0, 70.535615),
}


def rows(d6, d12, d18, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (607.957, 2.3, 1.80518),  # 1
        (56.671, 6.0, None),
        (124.681, 5.21, 1.58913),
        (-290.13, 0.1, None),
        (55.374, 6.96, 1.7725),  # 5
        (-374.17, d6, None),
        (147.629, 1.6, 1.83481),
        (21.699, 4.64, None),
        (-50.941, 1.5, 1.713),
        (20.748, 5.83, 1.80518),  # 10
        (-50.802, 1.5, 1.83481),
        (179.202, d12, None),
        (52.911, 4.59, 1.64769),
        (-46.149, 1.15, None),
        (-27.218, 1.7, 1.84666),  # 15
        (-172.838, 0.1, None),
        (43.086, 2.72, 1.6968),
        (119.162, d18, None),
        (57.461, 3.34, 1.7725),
        (-709.936, 0.1, None),  # 20
        (37.097, 8.48, 1.6935),
        (-38.522, 2.0, 1.71736),
        (-2463.768, 4.06, None),
        (242.418, 1.7, 1.834),
        (15.161, 6.47, 1.51454),  # 25
        (-99.092, 0.1, None),
        (123.491, 3.5, 1.68893),
        (-35.052, 1.33, None),
        (-20.432, 1.5, 1.83481),
        (-88.612, d30, None),  # 30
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
