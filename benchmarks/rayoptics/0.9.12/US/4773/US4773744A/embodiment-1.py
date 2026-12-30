"""Zoom lens, 11 elements, 39.7 to 101 mm, f/4.66 to 6.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d19, d23
    1: (3.799, 18.09, 10.043827),
    2: (10.836, 9.229, 29.480866),
    3: (15.815, 2.637, 59.505721),
}


def rows(d6, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (349.6939, 1.5, 1.834),  # 1
        (32.8369, 1.1, None),
        (41.7711, 3.48, 1.617),
        (298.9985, 0.2, None),
        (28.346, 5.2, 1.51633),  # 5
        (-98.2782, d6, None),
        (-33.2301, 1.3, 1.7725),
        (21.722, 0.8, None),
        (27.4664, 2.51, 1.80518),
        (-442.8216, 9.8233, None),  # 10
        (0.0, 1.9126, None),
        (-145.0362, 2.8, 1.62004),
        (-30.168, 0.1, None),
        (25.4422, 4.0, 1.58904),
        (-26.8413, 1.15, None),  # 15
        (-20.2236, 1.62, 1.74),
        (28.1734, 2.362, None),
        (56.8798, 3.29, 1.56873),
        (-20.1313, d19, None),
        (-32.6159, 3.297, 1.78472),  # 20
        (-18.0559, 1.5068, None),
        (-17.1348, 1.6, 1.7725),
        (125.4215, d23, None),  # 23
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
