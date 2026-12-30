"""Zoom lens, 10 elements, 28.98 to 77.3 mm, f/3.45 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d17, d21
    1: (33.68, 3.26, 37.729205),
    2: (11.92, 18.14, 37.716728),
    3: (1.33, 37.46, 37.679139),
}


def rows(d8, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (91.149, 2.84, 1.58913),  # 1
        (231.012, 0.15, None),
        (48.7, 1.5, 1.70154),
        (17.487, 10.45, None),
        (-71.531, 1.3, 1.6296),  # 5
        (44.903, 0.0, None),
        (29.443, 4.29, 1.74753),
        (147.99, d8, None),
        (30.165, 2.93, 1.63754),
        (-112.228, 1.05, None),  # 10
        (0.0, 0.0, None),
        (21.225, 2.48, 1.63258),
        (70.613, 0.96, None),
        (-129.15, 7.89, 1.74217),
        (16.579, 1.13, None),  # 15
        (43.86, 2.38, 1.56771),
        (-38.611, d17, None),
        (-46.91, 1.3, 1.66533),
        (91.756, 1.2, None),
        (412.132, 3.46, 1.65268),  # 20
        (-36.343, d21, None),  # 21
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
