"""Zoom lens, 9 elements, 36.023 to 68.795 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d18
    1: (32.883, 43.093994),
    2: (14.14, 52.404025),
    3: (0.083, 65.730904),
}


def rows(d6, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (43.524, 1.5, 1.713),  # 1
        (26.068, 4.9, None),
        (98.49, 2.3, 1.6968),
        (34.319, 11.4, None),
        (33.114, 3.8, 1.80518),  # 5
        (43.047, d6, None),
        (38.412, 5.0, 1.62041),
        (-273.441, 0.1, None),
        (301.136, 2.4, 1.62041),
        (-777.16, 2.5, None),  # 10
        (20.877, 5.6, 1.62041),
        (53.182, 3.0, None),
        (-125.912, 2.5, 1.80518),
        (20.055, 2.9, None),
        (-157.736, 3.3, 1.62588),  # 15
        (-31.259, 0.1, None),
        (58.587, 2.5, 1.62588),
        (168.201, d18, None),  # 18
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
