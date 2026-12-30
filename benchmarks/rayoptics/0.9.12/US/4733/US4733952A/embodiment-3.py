"""Zoom lens, 8 elements, 36 to 68 mm, f/3.4 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (22.682, 0.989, 39.405145),
    2: (9.949, 4.848, 45.239122),
    3: (0.66, 10.288, 53.484375),
}


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (32.574, 1.88, 1.6968),  # 1
        (17.315, 7.5, None),
        (-142.417, 1.84, 1.6968),
        (145.938, 0.46, None),
        (23.437, 2.97, 1.76182),  # 5
        (31.219, d6, None),
        (24.748, 2.99, 1.713),
        (-712.429, 1.98, None),
        (17.213, 3.1, 1.713),
        (32.004, 0.97, None),  # 10
        (-379.221, 3.0, 1.80518),
        (15.163, 3.06, None),
        (156.379, 2.67, 1.68893),
        (-36.529, d14, None),
        (36.62, 2.09, 1.5168),  # 15
        (52.1, d16, None),  # 16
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
