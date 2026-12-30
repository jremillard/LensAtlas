"""Camera lens, 10 elements, 100 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d14, d20
    1: (1e10, 6.0, 22.0, 45.027702),
    2: (260.3, 15.34, 20.13, 74.93176),
    3: (159.1, 27.1, 0.9, 105.274149),
}


def rows(d8, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (260.15, 3.7, 1.5168),  # 1
        (-133.407, 0.15, None),
        (35.892, 4.3, 1.6935),
        (153.53, 0.15, None),
        (26.981, 4.7, 1.72),  # 5
        (115.553, 0.35, None),
        (141.603, 2.5, 1.80741),
        (19.816, d8, None),
        (-156.251, 1.5, 1.7725),
        (63.457, 8.0, None),  # 10
        (-32.371, 3.5, 1.67339),
        (-24.084, 1.42, None),
        (-21.908, 3.0, 1.7725),
        (-25.98, d14, None),
        (-24.946, 2.5, 1.80741),  # 15
        (-38.122, 0.15, None),
        (-84.095, 3.5, 1.5168),
        (-31.289, 0.15, None),
        (74.84, 3.0, 1.5168),
        (-21276.576, d20, None),  # 20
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
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
