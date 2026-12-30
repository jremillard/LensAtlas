"""Zoom lens, 9 elements, 26 to 31 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18
    1: (8.08, 36.37),
    2: (3.67, 40.739),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (58.394, 2.88, 1.48749),  # 1
        (207.958, 0.1, None),
        (34.288, 1.16, 1.804),
        (12.987, 6.28, None),
        (-107.69, 1.2, 1.6779),  # 5
        (73.301, 5.23, None),
        (22.937, 2.77, 1.80518),
        (31.5, d8, None),
        (76.441, 2.77, 1.8061),
        (-51.242, 0.1, None),  # 10
        (18.113, 2.13, 1.8061),
        (55.678, 2.72, None),
        (-46.641, 4.98, 1.84666),
        (19.433, 1.15, None),
        (-1382.853, 2.23, 1.51823),  # 15
        (-17.26, 0.1, None),
        (-196.186, 1.74, 1.51633),
        (-33.448, d18, None),  # 18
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
