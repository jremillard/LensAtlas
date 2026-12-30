"""Fisheye projection lens with an image inside, 18 elements, 0.8914 mm, f/2.0804. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 28
EPD = 0.045  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (6.4247, 0.7, 2.001),  # 1
    (3.3347, 1.0732, None),
    (4.5107, 0.5, 2.001),
    (1.7846, 1.0969, None),
    (30.1047, 1.4, 1.8042),  # 5
    (-1.1554, 1.5, 1.74077),
    (-35.2975, 0.5097, None),
    (-5.2952, 1.595, 1.8042),
    (-3.1742, 0.15, None),
    (-54.4259, 1.6307, 1.8042),  # 10
    (-5.682, 0.8979, None),
    (-3.7221, 0.5, 1.64769),
    (-5.0535, 1.7001, None),
    (25.9371, 1.5, 1.84666),
    (-21.0684, 23.5277, None),  # 15
    (53.3683, 1.5, 1.83481),
    (-22.4517, 3.9682, None),
    (-6.2507, 1.0, 1.72916),
    (19.2497, 2.5, 1.71736),
    (-9.0854, 2.753, None),  # 20
    (6.4316, 1.733, 1.8042),
    (80.7531, 2.7494, None),
    (-23.2046, 0.5, 1.76182),
    (3.9372, 0.4494, None),
    (19.0726, 1.4004, 1.72916),  # 25
    (-2.5084, 0.5, 1.80518),
    (-26.1994, 0.15, None),
    (0.0, 0.15, None),
    (4.7979, 0.5, 1.91082),
    (3.6284, 1.2602, 1.48749),  # 30
    (-9.0801, 0.9392, None),
    (9.8118, 2.0, 1.72916),
    (17.6624, 1.0, None),
    (0.0, 3.6, 1.5168),
    (0.0, 0.45603, None),  # 35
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
