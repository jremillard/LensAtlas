"""Camera lens, 11 elements, 294 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d9, d14, d20
    1: (1e10, 34.6628, 5.134, 15.8406, 113.42931),
    2: (2228.5485, 34.6628, 16.0229, 4.9517, 113.428988),
}


def rows(d6, d9, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (117.124, 14.4, 1.49782),  # 1
        (9945.0, 0.3, None),
        (121.736, 16.8, 1.49782),
        (-410.068, 4.1, None),
        (-335.183, 4.7, 1.7495),  # 5
        (480.374, d6, None),
        (105.825, 3.5, 1.6968),
        (35.452, 14.4, 1.59319),
        (180.758, d9, None),
        (-9945.0, 6.6, 1.80384),  # 10
        (-80.453, 2.3, 1.58913),
        (119.561, 5.1, None),
        (-172.119, 2.3, 1.67025),
        (65.626, d14, None),
        (153.713, 7.6, 1.49782),  # 15
        (-70.534, 2.5, None),
        (-54.182, 2.3, 1.80458),
        (-174.411, 9.4, None),
        (-280.977, 5.4, 1.74),
        (-67.273, d20, None),  # 20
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
