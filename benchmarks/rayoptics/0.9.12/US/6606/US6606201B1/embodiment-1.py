"""Zoom lens for a projector, 13 elements, 40 to 29 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d13, d26
    1: (4.19, 0.722, 22.788, 6.998061),
    2: (7.695, 6.981, 13.023, 6.998542),
    3: (13.94, 13.459, 0.3, 6.998962),
}


def rows(d4, d8, d13, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (94.184, 2.5, 1.62041),  # 1
        (34.818, 12.068, None),
        (-75.764, 2.5, 1.618),
        (130.766, d4, None),
        (-157.615, 3.809, 1.717),  # 5
        (-59.242, 13.588, None),
        (86.24, 4.273, 1.68893),
        (-380.754, d8, None),
        (116.886, 3.663, 1.744),
        (-361.0, 2.669, None),  # 10
        (-118.455, 2.5, 1.7552),
        (77.083, 5.433, 1.62041),
        (-67.283, d13, None),
        (25.61, 6.362, 1.717),
        (45.578, 2.886, 1.61293),  # 15
        (19.824, 10.794, None),
        (-30.59, 2.5, 1.80518),
        (109.876, 4.467, None),
        (-117.806, 4.644, 1.62041),
        (-34.935, 0.3, None),  # 20
        (208.662, 5.472, 1.713),
        (-62.599, 0.3, None),
        (55.861, 6.574, 1.717),
        (-447.98, 2.0, None),
        (0.0, 28.0, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
print(json.dumps(out))
