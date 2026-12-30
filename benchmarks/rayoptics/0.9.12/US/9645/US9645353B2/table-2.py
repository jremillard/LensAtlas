"""Camera lens, 13 elements, 85.383 mm, f/1.835. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (73.9028, 5.364, 2.001),  # 1
    (566.6963, 1.819, None),
    (51.6297, 6.718, 1.437),
    (-561.2666, 1.5, 1.834),
    (105.4748, 3.174, None),  # 5
    (1023.6021, 1.5, 1.54814),
    (37.8688, 9.262, None),
    (37.2843, 4.583, 1.881),
    (103.0, 0.2, None),
    (65.6202, 1.3, 1.7552),  # 10
    (24.3217, 7.561, 1.497),
    (-1801.5179, 1.483, None),
    (344.5212, 1.2, 1.64769),
    (27.1594, 5.972, None),
    (0.0, 1.2, None),  # 15
    (70.6898, 3.128, 1.83481),
    (-210.3942, 0.5, None),
    (-908.0358, 1.0, 1.83481),
    (71.4025, 5.895, None),
    (-27.6685, 1.0, 1.72825),  # 20
    (73.2794, 7.325, 1.91082),
    (-43.2675, 0.2, None),
    (1368.9942, 5.495, 2.001),
    (-69.0631, 45.502, None),
    (0.0, 2.0, 1.5168),  # 25
    (0.0, 1.0, None),  # 26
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
