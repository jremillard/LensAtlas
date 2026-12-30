"""Zoom lens, 10 elements, 100 to 200 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d19
    1: (99.8316, 121.182743),
    2: (42.9479, 148.647626),
    3: (2.7253, 187.498874),
}


def rows(d9, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (206.703, 18.6, 1.62041),  # 1
        (769.754, 6.3, None),
        (671.617, 10.6, 1.80454),
        (-971.891, 4.3, 1.67003),
        (65.723, 19.4, None),  # 5
        (6124.694, 4.3, 1.62041),
        (205.649, 15.7, None),
        (96.714, 8.6, 1.80518),
        (141.027, d9, None),
        (311.7, 7.1, 1.6968),  # 10
        (-394.694, 0.3, None),
        (83.54, 9.4, 1.62041),
        (216.683, 0.3, None),
        (61.466, 9.7, 1.60311),
        (110.186, 11.1, None),  # 15
        (540.08, 8.9, 1.80518),
        (51.494, 16.0, None),
        (258.971, 8.9, 1.70154),
        (-137.347, d19, None),  # 19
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
