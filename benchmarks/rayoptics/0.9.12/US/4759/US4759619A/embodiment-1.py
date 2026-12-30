"""Wide-angle lens, 8 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d15
    1: (1e10, 38.618, 151.303247),
    2: (997.867481, 27.573, 162.275133),
}


def rows(d4, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (452.582, 11.928, 1.7106),  # 1
        (1563.231, 0.487, None),
        (117.218, 4.472, 1.51112),
        (62.786, d4, None),
        (167.395, 4.743, 1.5168),  # 5
        (48.647, 32.52, None),
        (135.029, 39.838, 1.77551),
        (-356.346, 14.413, None),
        (687.824, 15.65, 1.741),
        (-153.659, 10.586, 1.80518),  # 10
        (148.539, 6.504, None),
        (-137.606, 8.13, 1.62135),
        (-74.121, 0.487, None),
        (875.879, 11.382, 1.6583),
        (-115.002, d15, None),  # 15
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
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
