"""Zoom projection lens, 14 elements, 1 to 1.2646 mm, f/1.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d15, d18, d27
    1: (0.24813, 0.62723, 0.25188, 0.20833, 0.06404514),
    2: (0.18003, 0.46595, 0.43824, 0.25065, 0.0654121),
    3: (0.12543, 0.28551, 0.51793, 0.406, 0.06851878),
}


def rows(d6, d12, d15, d18, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (6.1993, 0.18389, 1.5168),  # 1
        (-4.2041, 0.02931, None),
        (4.2364, 0.05909, 1.58913),
        (0.8228, 0.50953, None),
        (-0.9007, 0.04727, 1.54072),  # 5
        (2.1948, d6, None),
        (9.0165, 0.17668, 1.71301),
        (-1.398, 0.0059, None),
        (1.7331, 0.17145, 1.83482),
        (-3.387, 0.00951, None),  # 10
        (-2.8306, 0.0453, 1.51823),
        (3.4714, d12, None),
        (8.4992, 0.14272, 1.80401),
        (-1.1282, 0.03939, 1.80519),
        (-2.8027, d15, None),  # 15
        (1.3338, 0.11136, 1.785914),
        (-3.7548, 0.03348, 1.6477),
        (0.8701, d18, None),
        (-0.7419, 0.04136, 1.84667),
        (1.2421, 0.21769, 1.62041),  # 20
        (-1.057, 0.13479, None),
        (3.1202, 0.17028, 1.84667),
        (-2.3038, 0.08462, None),
        (2.4306, 0.1137, 1.78591),
        (-55.9712, 0.15, None),  # 25
        (0.0, 0.84229, 1.51633),
        (0.0, d27, None),  # 27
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
out["f_group1"] = None  # this program cannot calculate it
out["f_group2"] = None  # this program cannot calculate it
out["f_group5"] = None  # this program cannot calculate it
print(json.dumps(out))
