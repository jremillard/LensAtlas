"""Zoom lens, 9 elements, 41 to 68 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d18
    1: (30.46, 37.162983),
    2: (3.17, 51.220572),
}


def rows(d6, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (238.573, 4.1, 1.4645),  # 1
        (-88.8, 0.68, None),
        (-123.0, 1.3, 1.883),
        (27.832, 4.27, None),
        (33.881, 3.88, 1.84666),  # 5
        (92.741, d6, None),
        (56.517, 2.71, 1.6968),
        (-445.92, 0.1, None),
        (19.465, 3.95, 1.64),
        (54.49, 0.1, None),  # 10
        (19.896, 1.81, 1.618),
        (24.75, 3.41, None),
        (45.992, 1.2, 1.84666),
        (12.0, 1.57, None),
        (13.703, 4.8, 1.48749),  # 15
        (16.331, 2.65, None),
        (37.468, 1.75, 1.84666),
        (178.352, d18, None),  # 18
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
