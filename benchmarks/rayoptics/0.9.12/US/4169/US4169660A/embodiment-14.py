"""Zoom lens, 11 elements, 100 to 190.97 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20
    1: (96.316, 121.00095),
    2: (44.285, 146.808433),
    3: (5.264, 183.763186),
}


def rows(d8, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (122.527, 22.76, 1.60311),  # 1
        (834.331, 1.94, None),
        (428.8, 4.16, 1.6968),
        (63.108, 18.36, None),
        (513.233, 4.16, 1.713142),  # 5
        (93.41, 18.72, None),
        (92.28, 10.83, 1.69895),
        (184.992, d8, None),
        (104.729, 19.71, 1.62041),
        (-124.514, 3.7, 1.62004),  # 10
        (-503.795, 6.94, None),
        (57.902, 14.1, 1.5168),
        (249.004, 7.42, None),
        (-241.908, 9.37, 1.80518),
        (-184.314, 2.78, 1.72825),  # 15
        (56.464, 8.78, None),
        (-199.298, 8.66, 1.62588),
        (-78.755, 0.28, None),
        (103.43, 7.96, 1.62588),
        (295.655, d20, None),  # 20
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
