"""Zoom lens, 13 elements, 70 to 210 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d14, d22
    1: (1.334, 30.664, 23.204, 40.953),
    2: (48.813, 0.082, 6.307, 40.953),
}


def rows(d5, d11, d14, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (127.282, 1.6, 1.80518),  # 1
        (70.8, 8.5, 1.5168),
        (-1000.0, 0.1, None),
        (92.0, 6.5, 1.5168),
        (-1503.739, d5, None),  # 5
        (-914.793, 2.8, 1.7552),
        (-78.0, 1.0, 1.77279),
        (50.4, 4.2, None),
        (-53.551, 1.0, 1.6516),
        (40.0, 3.5, 1.80518),  # 10
        (181.772, d11, None),
        (135.0, 5.2, 1.65844),
        (-33.3, 1.2, 1.80518),
        (-71.469, d14, None),
        (35.2, 5.3, 1.62041),  # 15
        (366.262, 1.9, None),
        (-204.0, 2.0, 1.80518),
        (516.558, 46.6, None),
        (-20.0, 2.3, 1.77279),
        (-36.519, 0.2, None),  # 20
        (82.964, 5.0, 1.51454),
        (-89.58, d22, None),  # 22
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
print(json.dumps(out))
