"""Zoom lens, 10 elements, 29.01 to 86.85 mm, f/4 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d15, d21
    1: (2.76, 15.14, 3.05, 37.971342),
    2: (17.72, 6.98, 2.39, 49.937129),
    3: (33.9, 1.14, 1.93, 64.437597),
}


def rows(d4, d10, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (72.441, 1.8, 1.84666),  # 1
        (46.414, 0.57, None),
        (50.556, 6.52, 1.7725),
        (1049.512, d4, None),
        (49.898, 1.5, 1.60311),  # 5
        (13.606, 6.65, None),
        (-41.85, 1.3, 1.804),
        (29.265, 0.43, None),
        (23.708, 3.06, 1.78472),
        (508.786, d10, None),  # 10
        (0.0, 1.0, None),
        (15.054, 3.63, 1.6516),
        (-109.302, 1.98, None),
        (-15.733, 1.5, 1.80518),
        (-102.508, d15, None),  # 15
        (-193.197, 4.5, 1.60717),
        (-15.378, 1.54, None),
        (48.844, 3.38, 1.48749),
        (-32.787, 2.55, None),
        (-11.961, 1.6, 1.83481),  # 20
        (-26.336, d21, None),  # 21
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
