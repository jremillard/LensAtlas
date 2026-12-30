"""Projection lens, 13 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.9684, 0.6099, 1.7454),  # 1
    (11.533, 0.2036, None),
    (2.4567, 0.1629, 1.6437),
    (1.5029, 0.3155, None),
    (2.8438, 0.1221, 1.7859),  # 5
    (1.463, 0.541, None),
    (-3.2741, 0.1018, 1.8467),
    (2.7837, 1.1966, None),
    (480.444, 0.3515, 1.5163),
    (-2.1739, 1.5415, None),  # 10
    (3.6902, 0.0936, 1.8044),
    (1.8652, 0.2997, 1.8052),
    (117.3455, 0.6992, None),
    (0.0, 0.8274, None),
    (2.9072, 0.2036, 1.8467),  # 15
    (1.8875, 0.1723, None),
    (-12.7493, 0.3738, 1.5182),
    (-0.9304, 0.0936, 1.8201),
    (-2.6965, 0.4662, None),
    (-26.4203, 0.3255, 1.7859),  # 20
    (-1.9952, 0.0122, None),
    (3.344, 0.4762, 1.6854),
    (-2.2395, 0.1018, 1.8467),
    (-47.8082, 0.6519, None),
    (0.0, 1.7426, 1.5163),  # 25
    (0.0, -0.000114, None),  # 26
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
out["f"] = focal_length(lens)
print(json.dumps(out))
