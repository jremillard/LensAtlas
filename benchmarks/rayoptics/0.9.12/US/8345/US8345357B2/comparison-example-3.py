"""Projection lens, 15 elements, 42.4 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (108.273, 2.4, 1.62299),  # 1
    (38.011, 8.834, None),
    (-648.29, 4.29, 1.7433),
    (-73.127, 7.166, None),
    (0.0, 1.8, 1.58913),  # 5
    (36.735, 12.253, None),
    (-30.275, 1.8, 1.62299),
    (-79.183, 3.648, None),
    (-456.655, 2.0, 1.62004),
    (64.469, 0.01, None),  # 10
    (64.469, 8.179, 1.6968),
    (-48.596, 1.558, None),
    (85.737, 4.603, 1.58913),
    (-168.973, 36.958, None),
    (0.0, 6.508, None),  # 15
    (-102.216, 1.8, 1.58913),
    (40.278, 5.039, None),
    (50.357, 4.254, 1.7552),
    (-1343.602, 4.129, None),
    (-214.698, 2.0, 1.6727),  # 20
    (58.25, 8.241, None),
    (74.724, 6.908, 1.497),
    (-74.724, 9.705, None),
    (75.375, 7.727, 1.497),
    (-75.375, 2.998, None),  # 25
    (-90.075, 2.2, 1.8061),
    (57.072, 4.947, None),
    (136.801, 6.432, 1.497),
    (-73.054, 0.3, None),
    (61.236, 7.331, 1.497),  # 30
    (-155.644, 9.5, None),
    (0.0, 70.0, 1.5168),
    (0.0, 3.0, None),
    (0.0, 3.0, 1.50847),
    (0.0, 2.8534, None),  # 35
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
