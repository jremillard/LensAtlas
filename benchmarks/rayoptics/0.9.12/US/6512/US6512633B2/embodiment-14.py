"""Telephoto lens with image stabilizer, 11 elements, 157 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d15, d23
    1: (21.8, 51.4335),
    2: (1.4, 71.834),
}


def rows(d15, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (81.399, 7.5, 1.4931),  # 1
        (2192.502, 0.2, None),
        (43.881, 8.0, 1.4931),
        (93.044, 0.2, None),
        (41.242, 6.2, 1.72),  # 5
        (70.249, 1.5, None),
        (82.442, 4.3, 1.721),
        (26.831, 20.8, None),
        (0.0, 1.4, None),
        (249.433, 3.2, 1.7552),  # 10
        (-45.174, 2.4, 1.7106),
        (89.45, 5.6, None),
        (-150.988, 2.4, 1.58144),
        (59.386, 9.1, None),
        (0.0, d15, None),  # 15
        (247.106, 4.8, 1.48749),
        (-90.068, 0.1, None),
        (60.802, 5.0, 1.85),
        (1646.551, 7.6, None),
        (-55.146, 2.0, 1.71736),  # 20
        (89.388, 14.8, None),
        (-2450.2, 5.6, 1.6968),
        (-47.024, d23, None),  # 23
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
print(json.dumps(out))
