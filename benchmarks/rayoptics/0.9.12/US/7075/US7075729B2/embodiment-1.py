"""Projection zoom lens, 9 elements, 22.3 to 26.7 mm, f/2.75 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d17, d20
    1: (18.413, 34.728, 0.483),
    2: (10.287, 39.622, 0.483),
}


def rows(d8, d17, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (81.787, 4.14, 1.56),  # 1
        (700.757, 0.143, None),
        (55.574, 8.204, 1.59),
        (20.466, 4.914, None),
        (94.482, 2.394, 1.71),  # 5
        (20.247, 15.017, None),
        (19.107, 2.033, 1.8),
        (19.996, d8, None),
        (40.252, 3.065, 1.6),
        (-88.087, 13.237, None),  # 10
        (-15.994, 1.978, 1.6),
        (-21.996, 6.932, None),
        (-112.917, 2.553, 1.64),
        (-25.513, 4.615, None),
        (75.213, 4.879, 1.54),  # 15
        (-18.746, 1.139, 1.81),
        (-63.977, d17, None),
        (0.0, 3.0, 1.49),
        (0.0, 0.483, None),
        (0.0, d20, None),  # 20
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
