"""Zoom lens, 10 elements, 28.8 to 67.2 mm, f/4.05 to 6.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d20
    1: (21.12, 18.898819),
    2: (8.32, 30.623912),
    3: (1.92, 44.303767),
}


def rows(d6, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (99.2669, 1.408, 1.79668),  # 1
        (17.6485, 3.84, None),
        (60.8589, 1.28, 1.84042),
        (32.2218, 1.92, None),
        (23.5811, 3.84, 1.7552),  # 5
        (64.192, d6, None),
        (19.8011, 2.816, 1.62041),
        (-435.6789, 3.84, None),
        (0.0, 1.28, None),
        (14.9697, 3.456, 1.53996),  # 10
        (-23.1114, 1.024, 1.86074),
        (1830.0156, 0.64, None),
        (-40.4057, 1.92, 1.84042),
        (13.8199, 0.64, None),
        (17.2987, 3.2, 1.65128),  # 15
        (-17.7363, 5.76, None),
        (-9.9014, 2.304, 1.744),
        (-9.8358, 3.84, None),
        (-9.8645, 1.536, 1.7481),
        (-21.6676, d20, None),  # 20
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
