"""Zoom lens, 12 elements, 72.096 to 204 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16, d19
    1: (4.131, 33.5805, 3.0465, 27.7833, 38.365181),
    2: (30.025, 16.4476, 13.7545, 21.911, 44.237755),
    3: (61.5658, 5.6836, 6.3285, 0.6221, 65.525076),
}


def rows(d5, d10, d13, d16, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (204.607, 2.4, 1.80458),  # 1
        (89.992, 5.35, 1.5168),
        (-541.033, 0.1, None),
        (60.03, 4.85, 1.5168),
        (260.216, d5, None),  # 5
        (-104.202, 1.8, 1.6968),
        (31.844, 2.85, 1.80458),
        (76.495, 2.8, None),
        (-31.568, 2.0, 1.6935),
        (-45.264, d10, None),  # 10
        (-515.483, 1.8, 1.74077),
        (122.815, 4.2, 1.5168),
        (-34.3, d13, None),
        (35.744, 5.0, 1.62374),
        (-32.277, 1.7, 1.75692),  # 15
        (430.414, d16, None),
        (105.651, 3.3, 1.71736),
        (-49.792, 1.7, 1.79668),
        (37.698, d19, None),  # 19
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
