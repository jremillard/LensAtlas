"""Zoom lens, 18 elements, 200 to 599.998 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d15, d20, d23, d30
    1: (5.085, 74.959, 5.954, 116.495313),
    2: (39.972, 37.109, 8.916, 116.494029),
    3: (51.319, 0.569, 34.109, 116.490593),
}


def rows(d15, d20, d23, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (306.274, 12.0, 1.49782),  # 1
        (-856.901, 0.5, None),
        (139.117, 5.6, 1.75692),
        (94.5, 20.0, 1.49782),
        (587.538, 68.558, None),  # 5
        (-906.01, 3.5, 1.72),
        (154.841, 6.0, None),
        (-406.52, 3.5, 1.74443),
        (190.0, 6.0, 1.68893),
        (-528.609, 27.72, None),  # 10
        (234.078, 5.5, 1.6228),
        (-719.345, 0.2, None),
        (215.355, 3.6, 1.7552),
        (145.0, 7.2, 1.5186),
        (-417.63, d15, None),  # 15
        (7497.915, 2.1, 1.67025),
        (71.432, 5.0, None),
        (-75.818, 2.3, 1.713),
        (65.0, 4.0, 1.86074),
        (350.389, d20, None),  # 20
        (147.921, 7.2, 1.48749),
        (-48.0, 2.4, 1.68893),
        (-95.814, d23, None),
        (64.7, 4.6, 1.51823),
        (107.229, 52.4, None),  # 25
        (120.0, 4.7, 1.6228),
        (-158.0, 14.8, None),
        (-65.7, 1.8, 1.79668),
        (63.0, 5.5, 1.6172),
        (-117.108, d30, None),  # 30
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
