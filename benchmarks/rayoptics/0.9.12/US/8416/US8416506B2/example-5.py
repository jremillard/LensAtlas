"""Zoom lens, 20 elements, 71.4 to 196 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d17, d22, d35
    1: (2.683, 24.804, 9.527, 17.138, 72.475519),
    2: (24.724, 16.117, 4.934, 8.376, 72.476885),
    3: (32.437, 2.0, 5.838, 13.875, 72.478888),
}


def rows(d7, d14, d17, d22, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (547.8686, 2.0, 1.85026),  # 1
        (127.0457, 9.0, 1.49782),
        (-387.4049, 0.1, None),
        (101.3137, 8.0, 1.49782),
        (-1800.9098, 0.1, None),  # 5
        (66.1166, 8.0, 1.49782),
        (235.5025, d7, None),
        (106.3241, 2.0, 1.834),
        (30.3987, 12.4957, None),
        (-72.3427, 2.0, 1.48749),  # 10
        (37.6638, 5.5, 1.84666),
        (303.0536, 4.1346, None),
        (-44.9339, 2.0, 1.603001),
        (-1269.0712, d14, None),
        (59.3815, 4.0, 1.717004),  # 15
        (227.8818, 2.0, 1.834807),
        (63.684, d17, None),
        (-274.5014, 4.0, 1.79952),
        (-75.2662, 0.1, None),
        (74.6839, 8.0, 1.603001),  # 20
        (-55.331, 2.0, 1.85026),
        (4084.7965, d22, None),
        (0.0, 2.0, None),
        (51.4321, 5.0, 1.49782),
        (2335.6701, 20.0, None),  # 25
        (213.2867, 4.0, 1.84666),
        (-57.2867, 1.5, 1.688931),
        (116.1082, 2.5, None),
        (-213.4066, 1.5, 1.58267),
        (57.4789, 5.0, None),  # 30
        (146.7888, 4.0, 1.518601),
        (-72.6641, 0.6223, None),
        (84.7129, 9.0, 1.51742),
        (-32.2458, 2.0, 1.85026),
        (-265.8952, d35, None),  # 35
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
