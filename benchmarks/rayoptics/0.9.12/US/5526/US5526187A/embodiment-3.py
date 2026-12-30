"""Zoom lens, 11 elements, 28.987 to 74.866 mm, f/3.85 to 9.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d19
    1: (6.903, 8.004759),
    2: (2.5, 45.8113),
}


def rows(d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-27.464, 1.79, 1.7495),  # 1
        (-32.311, 0.1, None),
        (-127.426, 3.5, 1.63854),
        (-25.565, 1.0, None),
        (-17.891, 5.0, 1.835),  # 5
        (9.029, 4.95, 1.69895),
        (-45.408, 0.1, None),
        (15.668, 2.5, 1.51823),
        (-10.452, 4.55, 1.834),
        (-14.471, 0.1, None),  # 10
        (76.301, 2.31, 1.5168),
        (-10.257, 5.0, 1.84666),
        (-23.028, d13, None),
        (-114.03, 2.14, 1.72825),
        (-14.228, 1.01, None),  # 15
        (-13.926, 1.1, 1.7725),
        (73.995, 3.26, None),
        (-8.981, 3.0, 1.757),
        (-32.427, d19, None),  # 19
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
