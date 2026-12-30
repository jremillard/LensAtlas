"""Zoom lens for a copying machine, 6 elements, 322.49 to 342.08 mm, f/11.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d7, d9, d13
    1: (8.437, 8.863, 8.863, 8.437, 743.0692),
    2: (6.92, 10.38, 10.38, 6.92, 625.7714),
    3: (7.393, 9.907, 9.907, 7.393, 559.7628),
    4: (9.911, 7.389, 7.389, 9.911, 462.7444),
}


def rows(d4, d6, d7, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (115.134, 22.723, 1.65844),  # 1
        (184.173, 11.427, None),
        (-147.958, 5.054, 1.61659),
        (213.061, d4, None),
        (-1191.611, 8.65, 1.744),  # 5
        (-116.524, d6, None),
        (0.0, d7, None),
        (116.524, 8.65, 1.744),
        (1191.611, d9, None),
        (-213.061, 5.054, 1.61659),  # 10
        (147.958, 11.427, None),
        (-184.173, 22.723, 1.65844),
        (-115.134, d13, None),  # 13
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
