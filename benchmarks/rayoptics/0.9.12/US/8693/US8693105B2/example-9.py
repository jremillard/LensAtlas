"""Zoom projection lens, 18 elements, 10 to 16.4 mm, f/2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.5  # no value depends on it

POSITIONS = {  # d11, d15, d21, d39
    1: (27.2754, 4.6531, 1.0354, 0.00289),
    2: (18.8919, 1.0172, 13.0547, 0.004692),
    3: (6.9006, 0.2606, 25.8026, 0.004986),
}


def rows(d11, d15, d21, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, index."""
    return [
        (45.9299, 3.2958, 1.51633),  # 1
        (-1272.8642, 0.1295, None),
        (32.6029, 1.0878, 1.713),
        (16.0461, 4.7192, None),
        (-65.7812, 0.9324, 1.618),  # 5
        (17.4318, 3.7953, None),
        (-47.5579, 0.7252, 1.8061),
        (78.198, 1.322, None),
        (43.2564, 0.7915, 1.76182),
        (20.2171, 5.7093, 1.8061),  # 10
        (-31.5136, d11, None),
        (-14.4923, 0.8029, 1.713),
        (-111.5868, 1.119, None),
        (-45.4442, 3.791, 1.57501),
        (-15.3715, d15, None),  # 15
        (-131.8496, 3.8114, 1.497),
        (-19.662, 0.1294, None),
        (-21.5083, 0.8728, 1.7552),
        (-45.089, 0.1295, None),
        (54.5055, 2.3731, 1.618),  # 20
        (-66.3736, d21, None),
        (-42.362, 0.518, 1.48749),
        (21.7869, 1.0, None),
        (0.0, 6.8288, None),
        (41.5083, 1.6191, 1.8061),  # 25
        (-62.9566, 16.6479, None),
        (27.1678, 0.518, 1.713),
        (17.4161, 0.9496, None),
        (37.2278, 2.9872, 1.497),
        (-17.4902, 1.0544, None),  # 30
        (-15.4182, 0.5076, 1.834),
        (28.143, 0.1875, None),
        (33.7712, 2.868, 1.497),
        (-29.0679, 0.0777, None),
        (30.6653, 3.9897, 1.497),  # 35
        (-18.8389, 5.6778, None),
        (0.0, 30.172, 1.51633),
        (0.0, 0.777, 1.50847),
        (0.0, d39, None),  # 39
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
