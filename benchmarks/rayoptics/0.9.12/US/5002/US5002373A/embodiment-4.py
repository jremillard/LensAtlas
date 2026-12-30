"""Zoom lens, 11 elements, 39.49 to 101 mm, f/4.66 to 6.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d19, d23
    1: (3.732, 17.823, 10.12204),
    2: (11.529, 9.597, 28.796909),
    3: (16.237, 3.518, 58.358233),
}


def rows(d6, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (414.8764, 1.5161, 1.834),  # 1
        (29.4481, 1.1001, None),
        (37.6915, 3.48, 1.617),
        (212.2179, 0.2007, None),
        (27.1089, 5.1997, 1.53996),  # 5
        (-96.7632, d6, None),
        (-34.3526, 1.6008, 1.7725),
        (22.0426, 0.7742, None),
        (30.0957, 2.5102, 1.80518),
        (-191.1137, 8.2165, None),  # 10
        (0.0, 3.4924, None),
        (-207.671, 2.7728, 1.64769),
        (-36.4365, 0.3002, None),
        (32.2618, 4.0186, 1.61484),
        (-28.618, 1.085, None),  # 15
        (-21.3225, 1.5474, 1.74),
        (28.9181, 0.8487, None),
        (42.6353, 4.2202, 1.60311),
        (-20.5612, d19, None),
        (-29.2738, 3.9408, 1.7847),  # 20
        (-17.6023, 1.6425, None),
        (-16.8277, 1.7892, 1.7725),
        (141.0844, d23, None),  # 23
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
