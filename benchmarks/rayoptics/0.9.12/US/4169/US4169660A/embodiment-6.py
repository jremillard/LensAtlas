"""Zoom lens, 10 elements, 100 to 190.975 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d19
    1: (91.158, 118.757),
    2: (39.1274, 144.577),
    3: (0.1063, 181.577),
}


def rows(d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (243.195, 22.8, 1.60311),  # 1
        (-800.7, 1.9, None),
        (-3010.471, 4.2, 1.6968),
        (67.127, 18.9, None),
        (640.572, 4.2, 1.713),  # 5
        (165.485, 15.8, None),
        (105.477, 10.8, 1.74077),
        (211.185, d8, None),
        (198.813, 12.5, 1.52),
        (-294.505, 0.3, None),  # 10
        (78.865, 13.0, 1.52),
        (449.942, 0.3, None),
        (54.224, 11.0, 1.52),
        (89.348, 10.8, None),
        (443.432, 4.2, 1.80518),  # 15
        (47.494, 16.6, None),
        (232.021, 2.8, 1.6516),
        (207.251, 7.8, 1.61293),
        (-127.066, d19, None),  # 19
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
