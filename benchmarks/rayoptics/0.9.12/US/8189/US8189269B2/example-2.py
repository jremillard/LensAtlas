"""Zoom lens, 15 elements, 203 to 485 mm, f/3.92 to 5.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d16, d21, d26
    1: (74.455, 46.821, 0.2, 32.182, 46.633655),
    2: (96.231, 27.971, 6.672, 20.741, 70.475177),
    3: (131.721, 14.938, 13.126, 0.2, 97.565765),
}


def rows(d5, d12, d16, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (347.4248, 2.2, 1.882997),  # 1
        (146.0225, 11.4567, 1.49782),
        (-562.8397, 0.2, None),
        (143.3073, 9.434, 1.49782),
        (-5914.973, d5, None),  # 5
        (-103.3794, 3.8878, 1.592701),
        (-64.4995, 1.0, None),
        (-84.9358, 1.5, 1.882997),
        (61.7704, 3.6004, 1.784723),
        (2004.3015, 8.6533, None),  # 10
        (-34.6015, 2.6259, 1.5168),
        (-39.7969, d12, None),
        (169.6277, 7.0348, 1.699998),
        (-54.313, 2.0, 1.86074),
        (-86.0482, 0.2, None),  # 15
        (0.0, d16, None),
        (125.8628, 2.9436, 1.49782),
        (962.3746, 0.2, None),
        (82.9966, 5.6727, 1.48749),
        (-102.7506, 2.0, 1.882997),  # 20
        (1126.4921, d21, None),
        (61.9956, 1.2, 1.882997),
        (32.1728, 19.0123, None),
        (-153.3232, 1.5, 1.7859),
        (27.2143, 5.4404, 1.85026),  # 25
        (2940.9598, d26, None),  # 26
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
