"""Zoom lens, 21 elements, 71.4 to 196 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d20, d22, d36
    1: (2.0, 24.33, 4.668, 21.95, 63.539256),
    2: (25.437, 12.566, 10.865, 4.08, 63.53922),
    3: (33.995, 2.0, 14.953, 2.0, 63.538961),
}


def rows(d7, d15, d20, d22, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (138.942, 2.0, 1.85026),  # 1
        (74.8515, 10.0, 1.49782),
        (499.1083, 0.1, None),
        (86.7613, 8.0, 1.49782),
        (437.0393, 0.1, None),  # 5
        (84.2569, 7.0, 1.49782),
        (938.7139, d7, None),
        (384.1157, 2.0, 1.8061),
        (35.6165, 9.6847, None),
        (-131.1744, 2.0, 1.48749),  # 10
        (42.3484, 4.5, 1.84666),
        (163.1687, 5.0588, None),
        (-53.5772, 4.0, 1.808095),
        (-32.5969, 2.0, 1.834807),
        (-234.9579, d15, None),  # 15
        (510.9139, 2.0, 1.85026),
        (86.7071, 7.0, 1.603001),
        (-83.2647, 0.1, None),
        (103.7337, 6.0, 1.603001),
        (-116.856, d20, None),  # 20
        (-103.1415, 2.5, 1.834807),
        (-342.0133, d22, None),
        (58.8589, 7.0, 1.834807),
        (-140.2358, 2.0, 1.84666),
        (198.9539, 3.0, None),  # 25
        (0.0, 20.0, None),
        (-183.3956, 4.0, 1.84666),
        (-45.0249, 2.0, 1.667551),
        (57.8421, 5.0, None),
        (383.356, 2.0, 1.719995),  # 30
        (39.1251, 7.0, 1.49782),
        (-82.1158, 0.1, None),
        (45.2987, 7.0, 1.49782),
        (-153.4974, 7.5493, None),
        (-47.9028, 2.0, 1.85026),  # 35
        (-82.5403, d36, None),  # 36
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
