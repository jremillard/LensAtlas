"""Zoom lens, 19 elements, 71.4 to 196 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d8, d15, d20, d34
    1: (2.0, 2.0, 25.91, 29.722, 61.103195),
    2: (8.56, 24.609, 14.258, 12.206, 61.102262),
    3: (10.0, 32.89, 3.0, 13.743, 61.101913),
}


def rows(d5, d8, d15, d20, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (1045.9991, 2.0, 1.834),  # 1
        (97.1615, 11.0, 1.49782),
        (-456.3712, 0.1, None),
        (101.1567, 9.0, 1.49782),
        (-557.8689, d5, None),  # 5
        (74.2367, 2.0, 1.804398),
        (51.0499, 11.0, 1.61772),
        (486.7171, d8, None),
        (1114.6545, 2.0, 1.834807),
        (36.6691, 7.8157, None),  # 10
        (-80.7935, 2.0, 1.48749),
        (39.9085, 5.5, 1.84666),
        (431.9436, 3.9771, None),
        (-53.1722, 2.0, 1.603001),
        (434.1583, d15, None),  # 15
        (-242.6876, 4.0, 1.795041),
        (-60.519, 0.1, None),
        (65.5165, 8.0, 1.603001),
        (-63.3283, 2.0, 1.84666),
        (290.8761, d20, None),  # 20
        (0.0, 2.0, None),
        (54.2771, 4.0, 1.49782),
        (155.7161, 0.1, None),
        (49.4783, 3.0, 1.49782),
        (79.4482, 20.0, None),  # 25
        (-135.1336, 4.0, 1.84666),
        (-38.1621, 2.0, 1.66446),
        (60.6022, 5.0, None),
        (105.0514, 5.0, 1.49782),
        (-95.4182, 7.0498, None),  # 30
        (81.3474, 6.0, 1.49782),
        (-92.9849, 2.741, None),
        (-40.2997, 2.0, 1.85026),
        (-82.0021, d34, None),  # 34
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
