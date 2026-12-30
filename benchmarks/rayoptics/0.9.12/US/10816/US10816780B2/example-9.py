"""Fisheye projection lens with an image inside, 25 elements, 1.399 mm, f/2.9015. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 42
EPD = 0.07  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (7.6101, 1.0, 2.001),  # 1
    (4.4591, 1.1047, None),
    (4.4476, 0.5002, 2.001),
    (2.0112, 1.2431, None),
    (-182.1584, 1.6788, 1.76458),  # 5
    (-2.565, 0.508, 1.826),
    (-19.2176, 0.2551, None),
    (-14.0894, 2.0908, 1.497),
    (-3.6153, 0.1904, None),
    (-34.8246, 1.758, 1.497),  # 10
    (-6.766, 0.2053, None),
    (-57.5034, 1.9012, 1.71401),
    (-7.9415, 0.8743, None),
    (-5.7897, 0.7698, 1.8283),
    (-9.1528, 0.3257, None),  # 15
    (28.695, 1.6836, 1.8042),
    (-42.3077, 0.2515, None),
    (8.5957, 2.7177, 1.8467),
    (431.8166, 0.653, None),
    (-30.0774, 6.9947, 1.77093),  # 20
    (342.8664, 2.0989, None),
    (-5.0713, 0.8107, 1.68341),
    (-6.2668, 0.4099, None),
    (-6.794, 0.861, 1.6303),
    (12.5251, 3.5541, None),  # 25
    (-14.3666, 1.9827, 1.80621),
    (-7.6513, 0.5926, None),
    (35.4224, 3.0, 1.80044),
    (-12.6439, 0.8013, None),
    (9.397, 1.6192, 1.78465),  # 30
    (20.7392, 1.6407, None),
    (-7.9646, 1.2727, 1.80858),
    (4.2241, 1.7977, 1.49697),
    (36.0248, 0.9399, None),
    (12.7467, 1.4722, 1.83456),  # 35
    (-7.8348, 0.15, None),
    (37.1039, 0.5012, 1.60758),
    (4.5971, 0.3414, None),
    (6.4723, 1.5081, 1.72319),
    (-3.48, 0.5, 1.73123),  # 40
    (4.7845, 0.3887, None),
    (0.0, 0.2119, None),
    (4.0037, 2.399, 1.8467),
    (2.5369, 1.9717, 1.497),
    (-11.0386, 1.213, None),  # 45
    (4.7957, 2.0757, 1.73293),
    (4.8609, 1.0, None),
    (0.0, 0.8, 1.5168),
    (0.0, 1.17782, None),  # 49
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
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
