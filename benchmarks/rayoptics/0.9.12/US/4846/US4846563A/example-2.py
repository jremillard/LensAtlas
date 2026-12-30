"""Zoom lens, 14 elements, 1 to 5.56 mm, f/1.6 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.0907, 1.5412, 0.2329, 1.189995),
    2: (1.5128, 0.2586, 0.0934, 1.190221),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (4.9314, 0.0945, 1.80518),  # 1
        (2.3926, 0.5042, 1.51633),
        (-10.2219, 0.0118, None),
        (2.1255, 0.3624, 1.60311),
        (11.9694, d5, None),  # 5
        (5.5784, 0.063, 1.6968),
        (0.9197, 0.2721, None),
        (-1.185, 0.063, 1.6968),
        (1.1855, 0.2285, 1.84666),
        (10.6989, d10, None),  # 10
        (-2.1763, 0.0788, 1.713),
        (-40.323, d12, None),
        (9.2309, 0.3545, 1.6968),
        (-1.7155, 0.0788, None),
        (0.0, 0.18, None),  # 15
        (3.0328, 0.2758, 1.65844),
        (-7.4073, 0.1534, None),
        (-1.7877, 0.0867, 1.84666),
        (-6.5984, 0.0118, None),
        (1.5956, 0.2994, 1.56384),  # 20
        (7.4734, 0.8036, None),
        (4.0283, 0.063, 1.834),
        (1.1962, 0.0561, None),
        (1.6708, 0.323, 1.51823),
        (-2.3852, 0.0118, None),  # 25
        (2.9824, 0.1418, 1.51742),
        (0.0, 0.3151, None),
        (0.0, 0.3151, 1.51633),
        (0.0, d29, None),  # 29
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
