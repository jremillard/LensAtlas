"""Camera lens, 9 elements, 392 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d14, d18
    1: (1e10, 18.2409, 19.6667, 95.369932),
    2: (3198.9257, 31.2163, 6.6913, 95.369653),
}


def rows(d9, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (233.537, 11.8, 1.49782),  # 1
        (-744.832, 1.0, None),
        (132.172, 16.6, 1.49782),
        (-712.757, 2.5, None),
        (-622.601, 5.2, 1.7495),  # 5
        (380.065, 65.83, None),
        (130.032, 3.5, 1.7481),
        (67.822, 10.4, 1.49782),
        (495.828, d9, None),
        (-90000.0, 5.7, 1.6727),  # 10
        (-95.818, 2.5, 1.5168),
        (110.854, 3.85, None),
        (-216.517, 2.5, 1.56384),
        (81.169, d14, None),
        (154.427, 5.7, 1.49782),  # 15
        (-154.427, 56.5, None),
        (0.0, 2.0, 1.5168),
        (0.0, d18, None),  # 18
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
