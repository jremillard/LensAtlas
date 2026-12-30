"""Zoom projection lens, 19 elements, 96.39 to 154.3 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d20, d39, d41
    1: (6.9, 34.15, 11.0, 13.63262),
    2: (24.7, 2.33, 25.03, 13.53841),
}


def rows(d8, d20, d39, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (-168.281, 3.0, 1.58913),  # 1
        (-250.323, 1.2, None),
        (182.115, 8.5, 1.497),
        (-182.115, 1.0, None),
        (76.767, 8.9, 1.7725),  # 5
        (1495.473, 2.0, None),
        (-1659.724, 3.0, 1.8061),
        (88.57, d8, None),
        (86.983, 5.7, 1.7725),
        (-596.427, 1.1, None),  # 10
        (-281.532, 2.6, 1.48749),
        (37.072, 14.3, None),
        (-118.479, 2.0, 1.48749),
        (86.916, 6.5, None),
        (-65.186, 2.8, 1.48749),  # 15
        (607.838, 3.4, None),
        (125.821, 6.2, 1.5927),
        (-134.162, 2.1, None),
        (-96.116, 2.6, 1.58913),
        (-1236.869, d20, None),  # 20
        (0.0, 3.0, None),
        (-202.574, 10.9, 1.456),
        (-40.888, 0.8, None),
        (-40.269, 2.3, 1.58913),
        (-92.13, 5.1, None),  # 25
        (129.693, 10.0, 1.4565),
        (-129.693, 0.5, None),
        (129.693, 10.0, 1.4565),
        (-129.693, 4.0, None),
        (-101.932, 3.0, 1.58913),  # 30
        (-674.891, 27.0, None),
        (178.904, 4.0, 1.7725),
        (85.847, 5.0, None),
        (927.613, 11.5, 1.497),
        (-59.13, 5.5, None),  # 35
        (-55.922, 3.0, 1.834),
        (-82.04, 0.3, None),
        (91.98, 8.9, 1.497),
        (0.0, d39, None),
        (0.0, 93.5, 1.5168),  # 40
        (0.0, d41, None),  # 41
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
print(json.dumps(out))
