"""Zoom lens, 11 elements, 6.18 to 34.917 mm, f/2 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.31  # no value depends on it

POSITIONS = {  # d4, d9, d10, d17, d25
    1: (1.1, 18.366, 8.356, 1.0, 1.504482),
    2: (12.039, 7.426, 6.02, 3.336, 1.504351),
    3: (18.466, 1.0, 1.5, 7.855, 1.505081),
}


def rows(d4, d9, d10, d17, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (31.2146, 1.2, 1.84666),  # 1
        (21.6454, 0.06, None),
        (22.1743, 3.5, 1.72916),
        (-796.466, d4, None),
        (-1267.1743, 0.8, 1.834),  # 5
        (9.6413, 1.91, None),
        (-13.937, 0.7, 1.6968),
        (11.6953, 2.6, 1.84666),
        (-41.5358, d9, None),
        (0.0, d10, None),  # 10
        (19.711, 2.7, 1.70154),
        (-32.0635, 0.15, None),
        (11.4825, 2.5, 1.62299),
        (128.6507, 0.66, None),
        (-20.3963, 0.8, 1.84666),  # 15
        (7.242, 4.4, 1.70154),
        (-16.8465, d17, None),
        (37.5428, 1.0, 1.757),
        (7.3588, 0.83, None),
        (21.8186, 2.1, 1.76182),  # 20
        (-23.6693, 4.5, None),
        (0.0, 3.5, 1.54771),
        (0.0, 1.0, None),
        (0.0, 0.6, 1.51633),
        (0.0, d25, None),  # 25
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
