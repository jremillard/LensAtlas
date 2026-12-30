"""Zoom lens, 10 elements, 39 to 107 mm, f/4.1 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d12, d18
    1: (3.0502, 5.1544, 13.6952, 7.389944),
    2: (12.327, 3.4619, 6.1109, 25.942363),
    3: (18.1566, 1.9829, 1.7602, 46.985085),
}


def rows(d3, d6, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (23.7089, 1.3, 1.80518),  # 1
        (17.2905, 3.0, 1.62041),
        (60.0753, d3, None),
        (-22.3825, 1.0, 1.78797),
        (17.1966, 2.5, 1.75692),  # 5
        (-61.4441, d6, None),
        (0.0, 1.0, None),
        (962.3482, 2.0, 1.62041),
        (-42.4347, 0.1, None),
        (44.7533, 3.0, 1.5186),  # 10
        (-11.0879, 1.0, 1.78472),
        (-18.6202, d12, None),
        (-34.0671, 2.6, 1.78472),
        (-17.1462, 1.3, None),
        (-17.9753, 1.3, 1.713),  # 15
        (-112.1175, 4.0, None),
        (-16.0, 1.2, 1.713),
        (-57.7215, d18, None),  # 18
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
