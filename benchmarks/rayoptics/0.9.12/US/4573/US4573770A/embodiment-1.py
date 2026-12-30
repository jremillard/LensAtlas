"""Telephoto lens, 8 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14
    1: (19.6181, 7.2647, 47.485688),
    2: (21.6039, 2.1367, 50.628943),
}


def rows(d6, d11, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (144.4586, 2.9054, 1.497),  # 1
        (-81.4129, 0.3106, None),
        (26.7945, 4.3918, 1.43389),
        (-87.9322, 1.161, None),
        (-83.218, 1.6889, 1.8044),  # 5
        (184.2057, d6, None),
        (-85.1515, 1.4686, 1.80518),
        (-22.7746, 0.8263, 1.6134),
        (20.4856, 1.4433, None),
        (-239.0739, 0.8262, 1.57309),  # 10
        (183.2627, d11, None),
        (58.0617, 0.8145, 1.62004),
        (34.5908, 2.1649, 1.618),
        (-59.4044, d14, None),  # 14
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
