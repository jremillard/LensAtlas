"""Zoom lens, 20 elements, 1 mm, f/1.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -0.000627, -1.815e-05, 3.07e-06, -1.531e-07),
    33: (0.0, 0.0001307, -4.9e-05, 1.077e-05, -2.187e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (135.0548, 1.6367, 1.58913),  # 1
    (21.9858, 6.3098, None),
    (87.9983, 2.7379, 1.65844),
    (-151.9657, 0.2842, None),
    (54.8202, 1.069, 1.6968),  # 5
    (27.0625, 6.3819, None),
    (55.0902, 2.92, 1.48749),
    (-47.7401, 0.3016, None),
    (22.1424, 0.9025, 1.84666),
    (15.9194, 5.1095, 1.4565),  # 10
    (-22.6561, 0.6837, 1.5168),
    (-124.6613, 0.3247, None),
    (15.9313, 2.3449, 1.48749),
    (-183.81, 0.5368, None),
    (91.4222, 0.2735, 1.883),  # 15
    (3.6956, 1.0809, None),
    (-4.6904, 0.9454, 1.7725),
    (3.3394, 1.6882, 1.84666),
    (45.5199, 14.8645, None),
    (0.0, 0.6047, None),  # 20
    (11.1968, 1.3505, 1.58913),
    (-10.4032, 0.2665, None),
    (11.0257, 0.5414, 1.84666),
    (5.2712, 1.3392, 1.58913),
    (-13.1584, 0.4727, None),  # 25
    (-12.2901, 0.484, 1.8042),
    (11.4654, 0.6227, None),
    (-14.1912, 1.4856, 1.64769),
    (4.9588, 1.4856, 1.84666),
    (165.9091, 6.8242, None),  # 30
    (13.0236, 1.5531, 1.48749),
    (-8.8958, 0.3449, None),
    (5.1931, 2.049, 1.58913),
    (-4.9541, 0.702, 1.84666),
    (-146.0034, 1.28, None),  # 35
    (0.0, 1.6731, 1.5168),
    (0.0, 0.804814, None),  # 37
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
