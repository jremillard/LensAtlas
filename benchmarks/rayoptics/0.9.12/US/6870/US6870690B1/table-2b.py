"""Zoom lens inside an infrared zoom lens, 15.6 to 45.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.78  # no value depends on it

POSITIONS = {  # object distance, d3, d4, d7
    1: (1e10, 1.0, 1.893, 17.95646),
    2: (1e10, 1.0, 12.15629, 11.89784),
    3: (1e10, 1.0, 17.84855, 2.0),
    4: (600.0, 4.59219, 17.84855, 2.0),
}


def rows(d3, d4, d7):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (24.222, 1.0, 1.62004),  # 1
        (12.50572, 5.0, 1.5168),
        (-100.61852, d3, None),
        (0.0, d4, None),
        (-18.59648, 1.4, 1.80518),  # 5
        (-8.66393, 1.0, 1.6779),
        (16.85901, d7, None),
        (24.98206, 1.0, 1.744),
        (8.65542, 4.0, 1.61272),
        (-69.8486, 4.95054, None),  # 10
        (0.0, 0.0, None),
        (42.76042, 2.0, 1.84666),
        (14.96671, 1.24397, None),
        (18.30312, 4.0, 1.6779),
        (-17.88973, 4.0, None),  # 15
        (0.0, 21.0, None),  # 16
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
print(json.dumps(out))
