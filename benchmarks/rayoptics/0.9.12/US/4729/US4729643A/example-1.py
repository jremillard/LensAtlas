"""Zoom lens, 12 elements, 71.97 to 202.54 mm, f/4.12 to 5.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d20
    1: (2.247, 22.2, 44.944),
    2: (21.734, 12.96, 48.785),
    3: (30.421, 1.277, 65.867),
}


def rows(d3, d8, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (48.907, 1.4, 1.80518),  # 1
        (34.577, 7.21, 1.5168),
        (-261.273, d3, None),
        (-73.159, 1.0, 1.6968),
        (20.85, 3.61, 1.80518),  # 5
        (51.473, 2.45, None),
        (-57.152, 1.0, 1.60311),
        (300.927, d8, None),
        (-2021.958, 2.73, 1.48749),
        (-52.159, 0.11, None),  # 10
        (32.396, 6.37, 1.5168),
        (-42.248, 1.0, 1.80518),
        (295.543, 0.25, None),
        (37.316, 3.56, 1.5168),
        (9135.126, 17.9, None),  # 15
        (59.483, 1.0, 1.744),
        (19.513, 4.25, 1.5927),
        (-60.312, 5.8, None),
        (-20.16, 1.0, 1.6968),
        (-274.291, d20, None),  # 20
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
