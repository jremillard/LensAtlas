"""Zoom lens, 9 elements, 36 to 102 mm, f/3.6 to 10.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d12, d18
    1: (14.825, 3.097129),
    2: (7.311, 20.788223),
    3: (0.751, 64.557985),
}


def rows(d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (24.146, 2.3, 1.62374),  # 1
        (32.639, 2.9, None),
        (-23.056, 5.0, 1.80411),
        (-5000.0, 0.2, None),
        (22.108, 2.4, 1.79631),  # 5
        (11.333, 8.4, 1.53996),
        (-24.703, 0.2, None),
        (32.101, 1.8, 1.5168),
        (622.28, 1.0, None),
        (0.0, 1.2, None),  # 10
        (213.5, 1.2, 1.50137),
        (-117.308, d12, None),
        (-25.991, 2.8, 1.79631),
        (-17.546, 2.5, None),
        (-21.798, 1.4, 1.78797),  # 15
        (-77.155, 5.3, None),
        (-13.772, 1.55, 1.713),
        (-29.443, d18, None),  # 18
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
