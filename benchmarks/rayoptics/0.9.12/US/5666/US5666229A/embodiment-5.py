"""Zoom lens, 10 elements, 39.116 to 111.489 mm, f/4.3 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d10, d14, d20
    1: (2.0592, 3.7321, 2.3167, 15.0631, 9.683669),
    2: (9.0674, 2.834, 3.2148, 8.0602, 24.89118),
    3: (15.3955, 1.4407, 4.6081, 1.7269, 51.31432),
}


def rows(d4, d8, d10, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (25.0989, 1.52, 1.80518),  # 1
        (17.1367, 0.633, None),
        (16.681, 4.18, 1.5168),
        (-1168.1795, d4, None),
        (-26.4996, 1.267, 1.79688),  # 5
        (12.0983, 0.633, None),
        (13.1901, 2.407, 1.80518),
        (71.0524, d8, None),
        (-132.9741, 1.9, 1.77279),
        (-30.5999, d10, None),  # 10
        (0.0, 1.9, None),
        (46.2375, 3.926, 1.5186),
        (-8.9901, 1.52, 1.80518),
        (-14.7818, d14, None),
        (-181.2302, 3.167, 1.80518),  # 15
        (-25.2922, 0.127, None),
        (-41.3488, 1.392, 1.84042),
        (137.0659, 4.813, None),
        (-15.252, 1.52, 1.713),
        (-103.1714, d20, None),  # 20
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
