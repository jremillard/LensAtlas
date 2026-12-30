"""Zoom lens, 10 elements, 46.3 to 72.8 mm, f/4.09 to 5.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d22
    1: (19.70929, 17.75357),
    2: (8.6012, 26.325266),
    3: (2.00066, 34.333866),
}


def rows(d6, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (152.6938, 2.0, 1.796681),  # 1
        (27.4491, 9.0, None),
        (763.5595, 2.0, 1.772789),
        (87.489, 1.95, None),
        (43.7638, 4.5, 1.804581),  # 5
        (147.3041, d6, None),
        (94.9146, 3.3, 1.61272),
        (-47.9371, 0.1, None),
        (33.9272, 4.1, 1.58913),
        (3625.2475, 1.3, None),  # 10
        (-41.7168, 2.5, 1.79504),
        (95.4478, 1.4, None),
        (-51.9798, 2.5, 1.5168),
        (-27.7921, 4.0, None),
        (0.0, 2.5, None),  # 15
        (0.0, 8.0, None),
        (-546.7999, 4.0, 1.5168),
        (-44.463, 26.4, None),
        (-20.4727, 2.0, 1.796681),
        (-42.1461, 0.1, None),  # 20
        (-1444.5685, 3.8, 1.772789),
        (-160.14, d22, None),  # 22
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
