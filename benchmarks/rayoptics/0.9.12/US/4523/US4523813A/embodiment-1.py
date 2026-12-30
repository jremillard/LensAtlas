"""Zoom lens, 9 elements, 36 to 67.9 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d17
    1: (56.288, 45.837296),
    2: (1.116, 65.714727),
}


def rows(d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (94.018, 2.5, 1.72),  # 1
        (29.091, 9.8, None),
        (-90.085, 1.8, 1.757),
        (76.554, 2.46, None),
        (59.156, 6.0, 1.8061),  # 5
        (-124.841, d6, None),
        (43.763, 6.0, 1.62041),
        (624.786, 0.1, None),
        (48.749, 4.0, 1.62041),
        (122.376, 3.5, None),  # 10
        (37.221, 7.5, 1.62041),
        (-42.933, 1.55, 1.757),
        (93.708, 2.83, None),
        (-160.76, 1.53, 1.7552),
        (26.176, 4.81, None),  # 15
        (239.203, 4.5, 1.7859),
        (-42.526, d17, None),  # 17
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
print(json.dumps(out))
