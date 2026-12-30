"""Zoom lens, 10 elements, 100 to 194.6 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d21
    1: (68.18, 115.07),
    2: (24.27, 152.9),
    3: (2.18, 189.94),
}


def rows(d6, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (178.634, 6.27, 1.6968),  # 1
        (56.371, 23.92, None),
        (-382.453, 4.87, 1.6968),
        (249.001, 6.12, None),
        (104.352, 8.4, 1.7552),  # 5
        (311.818, d6, None),
        (355.217, 8.39, 1.60311),
        (-220.166, 0.27, None),
        (91.776, 9.32, 1.60311),
        (277.367, 6.72, None),  # 10
        (0.0, 0.0, None),
        (73.036, 10.49, 1.58913),
        (329.914, 2.28, None),
        (-490.027, 17.11, 1.84666),
        (61.576, 3.83, None),  # 15
        (166.722, 12.06, 1.7495),
        (-109.306, 2.47, None),
        (-1621.772, 8.56, 1.58144),
        (81.85, 5.95, None),
        (145.805, 9.11, 1.6727),  # 20
        (2517.126, d21, None),  # 21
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
