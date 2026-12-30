"""Zoom lens, 7 elements, 36 to 68.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14
    1: (35.706, 46.616917),
    2: (0.052, 68.7681),
}


def rows(d6, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (47.226, 2.1, 1.6228),  # 1
        (22.7022, 7.878, None),
        (-456.3736, 2.0, 1.6228),
        (40.3657, 3.944, None),
        (35.5408, 4.17, 1.72342),  # 5
        (104.6907, d6, None),
        (52.7644, 6.343, 1.6583),
        (-102.0611, 2.009, None),
        (26.2833, 3.63, 1.6583),
        (107.5007, 3.93, None),  # 10
        (-73.0658, 6.64, 1.80518),
        (25.2538, 3.394, None),
        (318.6274, 3.282, 1.64769),
        (-28.9424, d14, None),  # 14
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
