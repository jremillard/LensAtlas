"""Camera lens, 11 elements, 45.003 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d18
    1: (1e10, 9.847),
    2: (4493.69, 11.171),
    3: (1345.0, 14.235),
    4: (440.0, 22.939),
    5: (220.0, 35.128),
}


def rows(d18):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (55.2609, 6.668, 1.71615),  # 1
        (-270.1164, 0.45, None),
        (24.483, 4.203, 1.48915),
        (16.9214, 8.71, None),
        (-36.8548, 2.6, 1.67158),  # 5
        (30.3056, 2.727, None),
        (-146.8179, 6.0, 1.48915),
        (30.1775, 3.8, 1.85504),
        (0.0, 4.959, None),
        (0.0, 8.319, None),  # 10
        (-153.2146, 8.0, 1.48915),
        (-19.4714, 2.45, 1.63004),
        (-39.1233, 10.939, None),
        (-107.1179, 2.7, 1.80922),
        (52.5152, 5.799, 1.48915),  # 15
        (-52.5152, 5.31, None),
        (104.4296, 8.033, 1.49845),
        (-46.7552, d18, None),
        (70.4321, 4.499, 1.48915),
        (0.0, 8.0, None),  # 20
        (0.0, 19.0, 1.51825),
        (0.0, 6.38, None),
        (0.0, 50.0, 1.71615),
        (0.0, 1.099769, None),  # 24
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
print(json.dumps(out))
