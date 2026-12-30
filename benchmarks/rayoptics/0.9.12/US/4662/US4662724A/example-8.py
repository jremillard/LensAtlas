"""Zoom lens, 14 elements, 60.4 to 209.7 mm, f/3.5 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d16, d24
    1: (0.92, 25.01, 3.02, 35.413957),
    2: (25.39, 13.86, 0.98, 48.579463),
    3: (42.94, 0.84, 6.33, 56.231682),
}


def rows(d5, d11, d16, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (158.176, 1.99, 1.7495),  # 1
        (59.926, 7.08, 1.48749),
        (-531.107, 0.17, None),
        (72.515, 6.47, 1.48749),
        (-318.82, d5, None),  # 5
        (-375.245, 1.9, 1.58144),
        (-93.241, 1.04, 1.78797),
        (35.662, 5.26, None),
        (-27.871, 1.04, 1.5168),
        (57.365, 3.11, 1.86074),  # 10
        (-248.203, d11, None),
        (134.364, 3.54, 1.53172),
        (-77.169, 0.17, None),
        (75.135, 5.87, 1.4645),
        (-39.495, 1.47, 1.79504),  # 15
        (-174.489, d16, None),
        (44.64, 6.56, 1.51823),
        (-62.64, 1.21, None),
        (-59.302, 1.73, 1.80518),
        (-110.434, 43.57, None),  # 20
        (-19.816, 1.99, 1.74443),
        (-34.439, 0.09, None),
        (182.589, 2.42, 1.64831),
        (-194.665, d24, None),  # 24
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
