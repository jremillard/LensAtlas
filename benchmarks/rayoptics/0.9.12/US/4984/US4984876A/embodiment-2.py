"""Zoom lens, 8 elements, 17.8 to 9.2 mm, f/1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d19
    1: (10.929, 2.8, 0.524146),
    2: (6.054, 8.862, 0.519648),
    3: (1.5, 11.788, 0.517919),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (28.571, 1.3, 1.80518),  # 1
        (18.51, 1.2, None),
        (21.945, 4.6, 1.7725),
        (-131.591, d4, None),
        (-398.359, 1.0, 1.7725),  # 5
        (8.312, 1.7, None),
        (8.645, 2.4, 1.80518),
        (10.669, d8, None),
        (0.0, 1.5, None),
        (9.525, 3.2, 1.7725),  # 10
        (-44.793, 2.2, None),
        (-10.396, 3.4, 1.80518),
        (11.678, 0.8, None),
        (83.678, 3.5, 1.7725),
        (-10.533, 0.1, None),  # 15
        (9.889, 3.6, 1.7725),
        (28.07, 2.0, None),
        (0.0, 8.6, 1.5168),
        (0.0, d19, None),  # 19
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
