"""Zoom lens, 8 elements, 28.807 to 53.484 mm, f/3.6 to 6.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d15
    1: (13.7672, 7.796674),
    2: (8.3752, 19.592118),
    3: (3.4752, 39.492945),
}


def rows(d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (197.859, 2.0, 1.5186),  # 1
        (19.388, 7.0, None),
        (24.521, 3.0, 1.54814),
        (136.978, 0.3, None),
        (13.789, 2.7, 1.51823),  # 5
        (31.717, 2.7, None),
        (-15.651, 2.5, 1.834),
        (17.163, 4.3, 1.51835),
        (-12.474, 0.2, None),
        (24.89, 2.0, 1.6172),  # 10
        (-47.535, d11, None),
        (-18.716, 1.9, 1.80458),
        (-15.044, 5.0, None),
        (-12.495, 1.3, 1.79631),
        (-54.769, d15, None),  # 15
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
