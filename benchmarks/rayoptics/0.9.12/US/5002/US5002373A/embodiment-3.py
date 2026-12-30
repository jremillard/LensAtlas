"""Zoom lens, 11 elements, 39.4 to 101 mm, f/4.63 to 6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d19, d23
    1: (3.466, 18.023, 10.042656),
    2: (11.616, 9.229, 28.469757),
    3: (16.508, 2.637, 57.616832),
}


def rows(d6, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (349.7088, 1.5, 1.834),  # 1
        (32.7103, 1.1, None),
        (43.0934, 3.48, 1.617),
        (418.8029, 0.2, None),
        (27.6719, 5.2, 1.51633),  # 5
        (-102.5407, d6, None),
        (-33.4624, 1.3, 1.7725),
        (21.4785, 0.8, None),
        (25.8782, 2.51, 1.80518),
        (12638.3302, 8.2359, None),  # 10
        (0.0, 3.5, None),
        (-155.2002, 2.8, 1.62004),
        (-30.4655, 0.1, None),
        (26.1095, 4.0, 1.58904),
        (-27.6198, 1.15, None),  # 15
        (-20.2113, 1.62, 1.74),
        (29.0662, 2.37, None),
        (50.8321, 3.285, 1.56873),
        (-20.3481, d19, None),
        (-32.1896, 3.297, 1.78472),  # 20
        (-17.963, 1.5068, None),
        (-17.0004, 1.6, 1.7725),
        (125.422, d23, None),  # 23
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
