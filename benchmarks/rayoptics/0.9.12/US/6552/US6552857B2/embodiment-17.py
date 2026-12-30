"""Lens with several focus positions, 8 elements, 124.12 to 123.76 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (15.05, 29.1, 3.02, 58.974609),
    2: (15.05, 9.75, 5.79, 75.519665),
    3: (6.42, 29.1, 3.02, 58.984656),
}


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (103.993, 7.61, 1.5924),  # 1
        (-210.005, 5.49, None),
        (63.688, 6.0, 1.5924),
        (100.064, 4.72, None),
        (-79.098, 2.68, 1.62973),  # 5
        (95.308, d6, None),
        (0.0, 1.48, None),
        (-2042.561, 1.5, 1.57024),
        (79.641, 5.13, None),
        (-63.539, 3.5, 1.7725),  # 10
        (-51.847, 0.1, None),
        (77.423, 6.23, 1.5924),
        (-79.423, d13, None),
        (-152.006, 4.72, 1.7725),
        (-46.354, d15, None),  # 15
        (-39.317, 1.7, 1.61641),
        (1037.828, d17, None),  # 17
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
