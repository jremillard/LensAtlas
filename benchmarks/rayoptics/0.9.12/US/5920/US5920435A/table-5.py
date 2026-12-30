"""Zoom lens, 18 elements, 72.1 to 174.59 mm, f/4.46 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d17, d22, d33
    1: (2.07229, 40.49327, 51.779979),
    2: (8.99829, 24.78764, 60.558486),
    3: (16.40685, 2.72357, 75.212578),
}


def rows(d17, d22, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (99.3894, 2.5, 1.86074),  # 1
        (46.6385, 3.7, None),
        (80.5978, 8.2, 1.86074),
        (-133.6957, 0.1, None),
        (275.4711, 1.8, 1.6172),  # 5
        (44.016, 9.9, None),
        (-47.9935, 1.8, 1.80384),
        (-204.3786, 0.1, None),
        (81.013, 3.9, 1.69895),
        (244.678, 1.99556, None),  # 10
        (98.8593, 4.7, 1.74443),
        (-179.1193, 0.1, None),
        (127.3209, 1.8, 1.78472),
        (34.4951, 6.9, 1.64),
        (-651.2001, 0.1, None),  # 15
        (72.0354, 3.5, 1.6968),
        (260.0235, d17, None),
        (-518.6393, 1.6, 1.80411),
        (22.2992, 5.2, 1.80458),
        (86.4079, 2.0, None),  # 20
        (-102.2451, 1.6, 1.80411),
        (102.2451, d22, None),
        (0.0, 1.0, None),
        (277.7932, 3.4, 1.6968),
        (-76.046, 0.1, None),  # 25
        (29.0602, 6.8, 1.48749),
        (-39.2003, 1.4, 1.80384),
        (39.2003, 4.8, 1.48749),
        (3998.0265, 13.4, None),
        (480.0183, 5.3, 1.74077),  # 30
        (-43.8032, 16.7, None),
        (-24.1714, 1.4, 1.80411),
        (-82.9678, d33, None),  # 33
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
