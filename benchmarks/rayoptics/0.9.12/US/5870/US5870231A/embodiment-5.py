"""Zoom lens, 12 elements, 9.184 to 71.664 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d5, d11, d18, d26
    1: (1.5, 40.2665, 5.6148, 8.310531),
    2: (24.314, 17.4506, 2.2756, 11.654081),
    3: (40.2665, 1.5, 5.1709, 8.752545),
}


def rows(d5, d11, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (76.0219, 2.0, 1.81264),  # 1
        (46.9449, 6.4925, 1.57098),
        (6147.6174, 0.1, None),
        (38.1539, 4.6362, 1.57098),
        (89.2921, d5, None),  # 5
        (122.7242, 1.2, 1.60548),
        (11.1739, 6.4347, None),
        (-25.8509, 1.2, 1.60548),
        (60.8049, 0.15, None),
        (25.0389, 2.5005, 1.84281),  # 10
        (73.3906, d11, None),
        (0.0, 1.0, None),
        (41.5393, 2.5, 1.6052),
        (-23.1523, 4.3883, None),
        (-14.2694, 1.5, 1.67158),  # 15
        (-272.406, 0.15, None),
        (21.9464, 5.7191, 1.6052),
        (16340.0003, d18, None),
        (264.4363, 5.9598, 1.6052),
        (-20.9687, 0.1904, None),  # 20
        (25.7396, 2.5, 1.6052),
        (-76.4829, 1.4358, None),
        (-17.3352, 2.0, 1.67158),
        (-98.2036, 2.0, None),
        (0.0, 5.0, 1.51825),  # 25
        (0.0, d26, None),  # 26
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
