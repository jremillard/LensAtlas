"""Zoom lens, 9 elements, 36 to 102 mm, f/3.7 to 10.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (16.066, 4.397366),
    2: (8.552, 22.088359),
    3: (1.992, 65.84843),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (27.34, 2.5, 1.62041),  # 1
        (39.977, 2.8, None),
        (-24.269, 8.1, 1.80218),
        (-5000.0, 0.2, None),
        (30.712, 2.5, 1.79631),  # 5
        (11.939, 8.1, 1.6172),
        (-67.221, 0.3, None),
        (43.816, 2.25, 1.5186),
        (-34.679, 1.44, None),
        (0.0, 0.6, None),  # 10
        (213.5, 1.2, 1.67003),
        (-200.174, d12, None),
        (-49.391, 3.0, 1.80384),
        (-21.897, 1.5, None),
        (-27.898, 1.2, 1.78797),  # 15
        (-2575.489, 5.8, None),
        (-14.526, 1.2, 1.79631),
        (-32.852, d18, None),  # 18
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
