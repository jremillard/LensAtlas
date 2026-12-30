"""Zoom lens, 9 elements, 76.5 to 147 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d14, d17
    1: (4.5, 21.304, 15.631, 37.121293),
    2: (16.948, 14.172, 10.315, 49.571435),
    3: (37.935, 2.0, 1.5, 70.560566),
}


def rows(d4, d8, d14, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (56.744, 1.8, 1.80518),  # 1
        (39.075, 1.0, None),
        (40.214, 4.5, 1.6968),
        (408.048, d4, None),
        (-47.181, 1.4, 1.5168),  # 5
        (47.901, 0.719, None),
        (57.197, 2.2, 1.80518),
        (165.966, d8, None),
        (71.878, 1.2, 1.84666),
        (28.332, 0.6, None),  # 10
        (29.805, 4.8, 1.62299),
        (-47.329, 0.12, None),
        (58.561, 3.0, 1.62041),
        (-6894.643, d14, None),
        (-122.813, 3.3, 1.7552),  # 15
        (-27.557, 1.8, 1.689),
        (37.534, d17, None),  # 17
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
