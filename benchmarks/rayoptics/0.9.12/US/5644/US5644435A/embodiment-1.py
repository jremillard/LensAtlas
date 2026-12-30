"""Zoom projection lens, 8 elements, 117 to 175.5 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d17
    1: (3722.0, 44.09, 190.1389),
    2: (3721.2, 18.72, 219.135),
    3: (3720.5, 1.8, 248.6432),
}


def rows(d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (104.48264, 2.0, 1.834),  # 1
        (49.9263, 15.38, None),
        (-429.10976, 2.0, 1.712999),
        (112.1686, 4.6, None),
        (81.09217, 8.0, 1.728251),  # 5
        (807.26338, d6, None),
        (0.0, 6.0, 1.712999),
        (-155.5925, 0.3, None),
        (81.20685, 5.0, 1.516798),
        (302.33825, 25.88, None),  # 10
        (0.0, 5.35, None),
        (-56.80327, 5.5, 1.717359),
        (238.43487, 7.6, None),
        (-167.34231, 5.0, 1.712999),
        (-66.76728, 0.3, None),  # 15
        (-1070.56266, 8.0, 1.563839),
        (-67.37806, d17, None),  # 17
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
