"""Camera lens, 12 elements, 38.804 to 153.202 mm, f/4.3 to 11.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d15, d21, d23
    1: (1.6326, 4.3754, 2.5316, 18.6826, 2.5116, 5.020646),
    2: (11.9215, 2.8045, 4.1025, 9.6691, 12.669, 16.450716),
    3: (19.1983, 2.3398, 4.5672, 4.9215, 20.5388, 26.847411),
    4: (26.2823, 1.8837, 5.0233, 1.8837, 28.2532, 28.626408),
}


def rows(d3, d9, d11, d15, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (59.4129, 4.2698, 1.48749),  # 1
        (-37.9306, 1.3814, 1.84666),
        (-63.2599, d3, None),
        (-30.9582, 1.0047, 1.835),
        (20.5865, 1.0047, None),  # 5
        (18.8731, 2.6372, 1.78472),
        (-47.1212, 0.5023, None),
        (-20.6854, 1.0047, 1.835),
        (-135.8101, d9, None),
        (323.8179, 2.0093, 1.48749),  # 10
        (-19.4306, d11, None),
        (0.0, 2.2605, None),
        (27.6565, 4.3953, 1.48749),
        (-12.2958, 1.2558, 1.84666),
        (-22.8266, d15, None),  # 15
        (-49.9703, 3.014, 1.84666),
        (-20.6312, 1.2583, None),
        (-26.6528, 1.2583, 1.788),
        (-65.6297, 3.9296, None),
        (-14.9671, 1.507, 1.788),  # 20
        (-64.1269, d21, None),
        (-51.9711, 1.0047, 1.62041),
        (-157.248, d23, None),  # 23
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
