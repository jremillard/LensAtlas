"""Zoom lens, 10 elements, 80.005 to 196.012 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d7, d10, d17
    1: (3.5, 18.954, 30.498, 77.19),
    2: (31.745, 4.5, 16.707, 77.19),
    3: (44.184, 7.268, 1.5, 77.19),
}


def rows(d5, d7, d10, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (77.754, 3.5, 1.785),  # 1
        (51.376, 8.0, 1.517),
        (-420.433, 0.35, None),
        (134.035, 4.0, 1.517),
        (259.541, d5, None),  # 5
        (-177.941, 2.8, 1.517),
        (77.435, d7, None),
        (-57.296, 4.5, 1.762),
        (-21.372, 1.8, 1.694),
        (123.126, d10, None),  # 10
        (31.323, 8.5, 1.569),
        (-21.549, 1.5, 1.785),
        (-112.601, 13.013, None),
        (350.487, 5.446, 1.785),
        (-34.561, 6.956, None),  # 15
        (-21.836, 1.5, 1.785),
        (-74.15, d17, None),  # 17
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
