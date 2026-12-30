"""Camera lens, 8 elements, 50.4 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d12, d14, d16
    1: (1e10, 4.2, 0.8, 0.8, 40.362157),
    2: (74.281573, 10.6, 24.1, 26.1, 40.308462),
}


def rows(d6, d12, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-325.25, 2.2, 1.72),  # 1
        (-59.14, 0.15, None),
        (21.27, 3.24, 1.7725),
        (77.63, 0.97, None),
        (-133.47, 1.5, 1.60562),  # 5
        (18.75, d6, None),
        (0.0, 3.8, None),
        (-16.41, 1.67, 1.7552),
        (-59.43, 3.65, 1.7725),
        (-19.4, 0.15, None),  # 10
        (-258.63, 2.4, 1.7725),
        (-40.59, d12, None),
        (150.63, 1.9, 1.65844),
        (-899.48, d14, None),
        (62.71, 1.75, 1.62299),  # 15
        (43.02, d16, None),  # 16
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
