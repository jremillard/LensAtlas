"""Zoom lens for television cameras, 27 elements, 8.8907 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33  # not given in the patent
EPD = 0.44  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (574.233, 7.0, 1.785),  # 1
    (147.083, 16.0, None),
    (271.402, 17.0, 1.516),
    (-17101.59, 0.2, None),
    (169.226, 20.0, 1.516),  # 5
    (-55807.89, 0.2, None),
    (171.489, 19.0, 1.603),
    (-1365.53, 8.279, None),
    (-333.416, 2.4, 1.883),
    (63.099, 7.3, None),  # 10
    (-400.732, 7.5, 1.785),
    (-46.469, 2.0, 1.62),
    (93.146, 5.5, None),
    (-185.314, 2.4, 1.62),
    (225.379, 5.6, None),  # 15
    (-70.541, 2.0, 1.62),
    (-2632.278, 5.5, 1.785),
    (-134.123, 203.89, None),
    (-213.828, 2.8, 1.728),
    (456.882, 11.8, 1.62),  # 20
    (-90.853, 0.2, None),
    (465.654, 11.8, 1.62),
    (-101.472, 2.8, 1.728),
    (-172.477, 0.2, None),
    (111.958, 11.2, 1.516),  # 25
    (-454.108, 5.75, None),
    (-58.702, 1.8, 1.652),
    (44.822, 8.0, 1.755),
    (183.422, 10.0, None),
    (-168.681, 2.0, 1.652),  # 30
    (341.707, 4.3, None),
    (-93.665, 6.0, 1.806),
    (-52.237, 45.0, None),
    (-253.235, 5.7, 1.497),
    (-74.636, 0.2, None),  # 35
    (129.994, 1.8, 1.772),
    (30.625, 12.4, 1.497),
    (-177.671, 0.2, None),
    (326.308, 11.3, 1.497),
    (-45.166, 1.8, 1.806),  # 40
    (-506.625, 0.2, None),
    (56.736, 9.3, 1.497),
    (-61.245, 1.0, None),
    (0.0, 33.0, 1.603),
    (0.0, 14.5, 1.517),  # 45
    (0.0, 20.08365, None),  # 46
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
