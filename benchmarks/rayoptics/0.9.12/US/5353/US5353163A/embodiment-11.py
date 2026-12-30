"""Zoom lens, 8 elements, 24.7 to 47 mm, f/4.01 to 7.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (12.7137, 5.857453),
    2: (6.9873, 19.737034),
    3: (3.4812, 35.909177),
}


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (16.304, 1.4, 1.6968),  # 1
        (8.307, 7.78, None),
        (18.085, 3.0, 1.60342),
        (-38.197, 1.5, None),
        (-17.064, 4.21, 1.79631),  # 5
        (14.089, 3.5, 1.5186),
        (-14.116, 0.2, None),
        (73.36, 2.5, 1.5186),
        (-15.127, d9, None),
        (-187.63, 4.0, 1.717),  # 10
        (-17.504, 0.5, None),
        (-19.518, 1.3, 1.7481),
        (119.152, 6.0, None),
        (-12.112, 1.2, 1.713),
        (-27.416, d15, None),  # 15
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
