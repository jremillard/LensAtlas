"""Zoom lens, 15 elements, 36.12 to 101.89 mm, f/3.1 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d16, d29
    1: (0.99, 20.81, 5.65, 38.353834),
    2: (17.38, 8.44, 1.18, 46.733646),
    3: (25.64, 1.0, 0.8, 49.072111),
}


def rows(d5, d13, d16, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (103.692, 2.5, 1.80518),  # 1
        (48.02, 8.8, 1.6968),
        (206.063, 0.1, None),
        (55.454, 5.9, 1.757),
        (256.388, d5, None),  # 5
        (207.783, 1.7, 1.83481),
        (25.867, 0.54, None),
        (26.913, 1.5, 1.7725),
        (18.155, 8.08, None),
        (-43.965, 1.3, 1.72916),  # 10
        (50.721, 0.15, None),
        (36.336, 3.4, 1.80518),
        (-161.141, d13, None),
        (0.0, 1.5, None),
        (54.706, 2.7, 1.6968),  # 15
        (2926.617, d16, None),
        (23.722, 4.47, 1.8061),
        (-166.959, 1.82, None),
        (-59.918, 1.35, 1.80518),
        (35.127, 4.65, None),  # 20
        (43.126, 1.25, 1.8061),
        (20.277, 4.07, 1.48749),
        (-249.542, 6.13, None),
        (-231.317, 4.39, 1.6223),
        (-23.389, 3.8, None),  # 25
        (-16.846, 1.5, 1.83481),
        (-43.553, 0.1, None),
        (128.272, 3.5, 1.65844),
        (-84.587, d29, None),  # 29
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
